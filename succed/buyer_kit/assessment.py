"""Judgement aids from the buyer skills, made reproducible: screen, concentration, owner dependence,
succession signals, company comparison, sector ranking, target list."""
from __future__ import annotations

from typing import Optional

from .. import config

CFG = "buyer_kit/kit_v1"
PROTECTED = {"edad", "age", "salud", "health", "familia", "family", "estado_civil", "religion", "nacionalidad"}


# ------------------------------------------------------------------ criba-de-oportunidades
def quick_screen(*, meets_mandatory_criteria: Optional[bool], ebitda_last_years: Optional[list[float]],
                 changes_explained: Optional[bool], top_customer_pct: Optional[float],
                 runs_a_month_without_owner: Optional[bool], asking_price: Optional[float],
                 purchase_capacity: Optional[float], sale_reason_verifiable: Optional[bool],
                 evidence: Optional[dict] = None) -> dict:
    """Five filters in order; stops at the first 'no'. A 'no' is never offset by a 'yes' elsewhere."""
    cfg = config.load(CFG)["quick_screen"]
    ev = evidence or {}

    def ans(v):
        return "falta dato" if v is None else ("sí" if v else "no")

    n = cfg["positive_ebitda_years"]
    if ebitda_last_years is None or len(ebitda_last_years) < n or changes_explained is None:
        beneficio = None
    else:
        beneficio = all(e > 0 for e in ebitda_last_years[-n:]) and changes_explained
    if top_customer_pct is None or runs_a_month_without_owner is None:
        dependencia = None
    else:
        dependencia = top_customer_pct <= cfg["max_top_customer_pct"] and runs_a_month_without_owner
    precio = None if asking_price is None or purchase_capacity is None else asking_price <= purchase_capacity
    filters = [
        ("encaje", meets_mandatory_criteria, "¿Cumple todos los criterios obligatorios de la ficha?"),
        ("beneficio", beneficio, f"¿EBITDA de los últimos {n} años y explicación de los cambios?"),
        ("dependencia", dependencia, "¿Peso del cliente mayor y aguanta un mes sin el dueño?"),
        ("precio", precio, "¿Precio pedido y capacidad de compra del comprador?"),
        ("motivo", sale_reason_verifiable, "¿Por qué vende y cómo se comprueba?"),
    ]
    results, stopped, questions = [], None, []
    for name, val, q in filters:
        results.append({"filter": name, "answer": ans(val), "evidence": ev.get(name)})
        if val is None:
            questions.append(q)
        if val is False:
            stopped = name
            break
    verdict = (f"Descartar: falla el filtro '{stopped}'" if stopped
               else "Pedir datos antes de seguir" if questions else "Seguir: pasa los cinco filtros")
    return {"verdict": verdict, "stopped_at": stopped, "filters": results, "questions": questions,
            "note": "Los umbrales son de partida; cámbialos antes de mirar la empresa, no después"}


# ------------------------------------------------------------------ concentracion-de-clientes
def customer_concentration(sales_by_year: dict[str, dict[str, float]], *, groups: Optional[dict[str, str]] = None,
                           gross_margin_pct: Optional[float] = None, avoidable_costs: Optional[dict[str, float]] = None,
                           ebitda: Optional[float] = None) -> dict:
    """sales_by_year: {"2023": {"Cliente A": 120, ...}}. groups merges customers of the same group."""
    groups = groups or {}
    merged = {}
    for y, d in sales_by_year.items():
        m: dict[str, float] = {}
        for cust, v in d.items():
            g = groups.get(cust, cust)
            m[g] = m.get(g, 0) + v
        merged[y] = m
    years = sorted(merged)
    table = []
    for y in years:
        tot = sum(merged[y].values())
        ranked = sorted(merged[y].values(), reverse=True)
        table.append({"year": y, "total": round(tot, 2), "top1_pct": round(100 * sum(ranked[:1]) / tot, 1),
                      "top5_pct": round(100 * sum(ranked[:5]) / tot, 1), "top10_pct": round(100 * sum(ranked[:10]) / tot, 1)})
    sets = [set(merged[y]) for y in years]
    churn = {"repeat_all_years": len(set.intersection(*sets)) if sets else 0,
             "lost_since_first_year": len(sets[0] - sets[-1]) if len(sets) > 1 else None,
             "new_since_first_year": len(sets[-1] - sets[0]) if len(sets) > 1 else None}
    out = {"by_year": table, "retention": churn, "warnings": []}
    last = merged[years[-1]] if years else {}
    if gross_margin_pct is None or ebitda is None:
        out["missing"] = [k for k, v in (("gross_margin_pct", gross_margin_pct), ("ebitda", ebitda)) if v is None]
        return out
    gm = gross_margin_pct / 100
    if avoidable_costs is None:
        out["warnings"].append("Sin margen ni costes evitables por cliente: se usa el margen medio (aproximación)")
    avoid = avoidable_costs or {}
    top = sorted(last.items(), key=lambda kv: kv[1], reverse=True)
    if top:
        c1, s1 = top[0]
        loss1 = s1 * gm - avoid.get(c1, 0)
        out["scenario_lose_top1"] = {"customer": c1, "ebitda_loss": round(loss1, 2), "ebitda_after": round(ebitda - loss1, 2)}
        loss3 = sum(s * 0.5 * gm - 0.5 * avoid.get(c, 0) for c, s in top[:3])
        out["scenario_top3_lose_half"] = {"customers": [c for c, _ in top[:3]], "ebitda_loss": round(loss3, 2),
                                          "ebitda_after": round(ebitda - loss3, 2)}
    out["ask_for_each_large_customer"] = ["contrato y fecha de fin", "quién lleva la relación",
                                          "¿cambia el contrato si se vende la empresa?"]
    return out


# ------------------------------------------------------------------ dependencia-del-dueno
def owner_dependence(tasks: dict[str, dict], *, replacement_hires: Optional[list[dict]] = None,
                     licenses_in_owner_name: Optional[list[str]] = None) -> dict:
    """tasks: {task: {score: 0-3, who?, backup?, weeks_to_learn?}} for the 12 tasks in config."""
    cfg = config.load(CFG)["owner_dependence"]
    rows, missing = [], []
    for t in cfg["tasks"]:
        d = tasks.get(t)
        if d is None or d.get("score") is None:
            missing.append(t)
            rows.append({"task": t, "score": None, "note": "sin dato"})
            continue
        if not 0 <= d["score"] <= 3:
            return {"error": f"{t}: la nota va de 0 a 3"}
        rows.append({"task": t, **d})
    total = sum(r["score"] for r in rows if r["score"] is not None)
    b = cfg["bands"]
    band = None if missing else "baja" if total <= b["baja"] else "media" if total <= b["media"] else "alta"
    hires = replacement_hires or []
    out = {"tasks": rows, "score": total, "out_of": 36, "band": band, "missing": missing,
           "replacement_cost_per_year": round(sum(h.get("annual_cost", 0) for h in hires), 2), "hires": hires,
           "double_count_warning": "Este coste también baja el EBITDA normalizado: cuéntalo una sola vez"}
    if licenses_in_owner_name:
        out["top_alert"] = f"Títulos o licencias a nombre del dueño: {', '.join(licenses_in_owner_name)}"
    if missing:
        out["note"] = "Faltan tareas: la banda no se da hasta tener las 12"
    return out


# ------------------------------------------------------------------ senales-de-relevo
def succession_signals(signals: dict[str, Optional[bool]], sources: Optional[dict[str, str]] = None) -> dict:
    """Public company signals only. Personal data (age, health, family) is refused."""
    cfg = config.load(CFG)["succession"]
    leaked = {k for k in signals if k.lower() in PROTECTED}
    if leaked:
        return {"error": f"Datos personales no permitidos: {sorted(leaked)}. Solo registros públicos de la empresa"}
    unknown = set(signals) - set(cfg["signals"])
    if unknown:
        return {"error": f"Señales no reconocidas: {sorted(unknown)}"}
    src = sources or {}
    rows = [{"signal": s, "value": "sin dato" if signals.get(s) is None else ("sí" if signals[s] else "no"),
             "source": src.get(s)} for s in cfg["signals"]]
    checked = sum(1 for s in cfg["signals"] if signals.get(s) is not None)
    yes = sum(1 for s in cfg["signals"] if signals.get(s))
    no_source = [r["signal"] for r in rows if r["value"] == "sí" and not r["source"]]
    if checked < cfg["min_checked"]:
        level = "no se sabe"
    elif yes >= cfg["alta_min_yes"]:
        level = "alta"
    elif yes >= cfg["media_min_yes"]:
        level = "media"
    else:
        level = "baja"
    return {"signals": rows, "checked": checked, "yes": yes, "probability": level, "yes_without_source": no_source,
            "assumptions": [f"Cortes alta ≥{cfg['alta_min_yes']} y media ≥{cfg['media_min_yes']} señales: supuesto de Succed"],
            "reminder": "Busca la explicación contraria de cada 'sí' antes de contactar. Son probabilidades, no certezas"}


# ------------------------------------------------------------------ comparador-de-empresas
FIELDS = {  # field: higher is better?
    "ventas": True, "crecimiento_pct": True, "margen_ebitda_pct": True, "ebitda_normalizado": True,
    "inversion_reposicion": False, "caja_libre": True, "cliente_mayor_pct": False, "papel_del_dueno": False,
    "empleados": None, "precio": False, "precio_entre_ebitda": False, "pago_inicial": False}


def compare_companies(companies: list[dict]) -> dict:
    """companies: [{name, year, ebitda_definition, <12 fields>}]. No summed score, by design."""
    years = {c.get("year") for c in companies}
    defs = {c.get("ebitda_definition") for c in companies}
    warnings = []
    if len(years) > 1:
        warnings.append(f"Años distintos: {sorted(map(str, years))}. Pásalas al mismo año")
    if len(defs) > 1:
        warnings.append(f"Definiciones de EBITDA distintas: {sorted(map(str, defs))}")
    rows = []
    for f, higher in FIELDS.items():
        vals = {c["name"]: c.get(f) for c in companies}
        known = {k: v for k, v in vals.items() if v is not None}
        best = worst = None
        if higher is not None and len(known) >= 2:
            best = max(known, key=known.get) if higher else min(known, key=known.get)
            worst = min(known, key=known.get) if higher else max(known, key=known.get)
        rows.append({"field": f, "values": {k: ("sin dato" if v is None else v) for k, v in vals.items()},
                     "best": best, "worst": worst})
    return {"table": rows, "warnings": warnings,
            "rule": "Un hueco es 'sin dato', nunca empate. No se suman puntos: la recomendación se explica con palabras"}


# ------------------------------------------------------------------ ranking-de-sectores
def sector_ranking(sectors: list[dict]) -> dict:
    """sectors: [{name, buyer_familiarity: 0-5, scores: {criterion: {score: 1-5, source?, date?}}}]."""
    cfg = config.load(CFG)["sectors"]
    ranked, excluded = [], []
    for s in sectors:
        sc = s.get("scores", {})
        missing = [c for c in cfg["criteria"] if not sc.get(c) or sc[c].get("score") is None]
        if len(missing) > cfg["max_missing"]:
            excluded.append({"name": s["name"], "missing": missing})
            continue
        rows = []
        for c in cfg["criteria"]:
            d = sc.get(c) or {}
            if d.get("score") is not None and not 1 <= d["score"] <= 5:
                return {"error": f"{s['name']}.{c}: la nota va de 1 a 5"}
            rows.append({"criterion": c, "score": d.get("score"),
                         "label": "sin dato" if d.get("score") is None else ("fuente" if d.get("source") else "opinión"),
                         "source": d.get("source"), "date": d.get("date")})
        total = sum(r["score"] or 0 for r in rows)
        ranked.append({"name": s["name"], "total": total, "out_of": 40, "missing": missing,
                       "buyer_familiarity": s.get("buyer_familiarity", 0), "criteria": rows})
    ranked.sort(key=lambda r: (-r["total"], -r["buyer_familiarity"]))
    return {"ranking": ranked, "excluded": excluded,
            "rule": "Con la misma nota gana el sector que el comprador conoce mejor"}


# ------------------------------------------------------------------ lista-de-objetivos
def rank_targets(companies: list[dict]) -> dict:
    """companies: [{name, municipality, encaje, relevo, acceso, cercania (each 0-1), dato_propio?, via?}]."""
    cfg = config.load(CFG)["targets"]
    pts = cfg["points"]
    rows = []
    for c in companies:
        parts = {k: c.get(k) for k in pts}
        miss = [k for k, v in parts.items() if v is None]
        score = sum(pts[k] * (v or 0) for k, v in parts.items())
        rows.append({"name": c["name"], "municipality": c.get("municipality"), "score": round(score, 1),
                     "missing": miss, "dato_propio": c.get("dato_propio") or "sin dato", "via": c.get("via")})
    rows.sort(key=lambda r: -r["score"])
    top = rows[:cfg["top_n"]]
    for i, r in enumerate(top):
        r["week"] = i // cfg["per_week"] + 1
    return {"targets": top, "total_in": len(rows),
            "note": "Si una empresa no tiene dato propio queda 'sin dato': nunca una frase que valga para todas"}
