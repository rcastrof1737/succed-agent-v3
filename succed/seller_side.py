"""Seller door and two-sided demand (fusion from relevofamiliar.com public pages, re-implemented).

- sellability_diagnostic: six traffic lights, a 1-10 score and the main weak point.
- value_levers: euro impact of each improvement on value, ranked by impact per unit of effort.
- seller_net_proceeds: compare ways to sell with tax rates the seller's adviser supplies (no tax law built in).
- mandate_card / buyer_demand / listing_metrics: reverse disclosure and demand counts from Succed's own data.
"""
from __future__ import annotations

from datetime import date
from typing import Optional

from . import config, disclosure
from .models import Thesis
from .store import Store

CFG = "buyer_kit/seller_v1"
LIGHTS = ("verde", "ambar", "rojo")


def sellability_diagnostic(areas: dict[str, Optional[str]], *, evidence: Optional[dict] = None,
                           owner_dependence_band: Optional[str] = None,
                           top_customer_pct: Optional[float] = None) -> dict:
    """areas: {area: verde|ambar|rojo|None}. Owner dependence and customers can be derived from engine results."""
    cfg = config.load(CFG)["sellability"]
    lights = dict(areas)
    derived = {}
    if owner_dependence_band and not lights.get("dependencia_del_dueno"):
        lights["dependencia_del_dueno"] = cfg["derive"]["owner_dependence_band"][owner_dependence_band]
        derived["dependencia_del_dueno"] = f"owner_dependence band '{owner_dependence_band}'"
    if top_customer_pct is not None and not lights.get("clientes"):
        d = cfg["derive"]["top_customer_pct"]
        lights["clientes"] = "verde" if top_customer_pct <= d["verde_max"] else "ambar" if top_customer_pct <= d["ambar_max"] else "rojo"
        derived["clientes"] = f"cliente mayor {top_customer_pct}% de las ventas"
    bad = {k: v for k, v in lights.items() if v is not None and v not in LIGHTS}
    if bad:
        return {"error": f"Semáforo no válido: {bad}; usa verde, ambar o rojo"}
    unknown = set(lights) - set(cfg["areas"])
    if unknown:
        return {"error": f"Áreas no reconocidas: {sorted(unknown)}"}
    rows = [{"area": a, "light": lights.get(a) or "sin dato", "evidence": (evidence or {}).get(a), "derived_from": derived.get(a)}
            for a in cfg["areas"]]
    missing = [r["area"] for r in rows if r["light"] == "sin dato"]
    out = {"areas": rows, "missing": missing}
    if missing:
        out["note"] = "La nota no se da hasta tener las seis áreas"
        return out
    pts = sum(cfg["points"][r["light"]] for r in rows)
    weak = next((a for a in cfg["priority"] if lights[a] == "rojo"), None) or \
        next((a for a in cfg["priority"] if lights[a] == "ambar"), None)
    out.update({"score_1_to_10": round(max(1.0, pts / 12 * 10), 1), "main_weak_point": weak,
                "assumptions": ["Verde 2, ámbar 1, rojo 0 sobre 12 puntos: supuesto de Succed, ajustable en config"]})
    return out


def value_levers(*, ebitda: Optional[float], multiple: Optional[float], levers: list[dict]) -> dict:
    """levers: [{name, ebitda_delta?, multiple_delta?, effort 1-5, months?, evidence?}]. Effects are not summed:
    levers interact, so each is priced alone against the base."""
    if ebitda is None or multiple is None:
        return {"missing": [k for k, v in (("ebitda", ebitda), ("multiple", multiple)) if v is None]}
    cfg = config.load(CFG)["levers"]
    base = ebitda * multiple
    rows, errors = [], []
    for lv in levers:
        e = lv.get("effort")
        if e is None or not 1 <= e <= 5:
            errors.append(f"'{lv.get('name')}': esfuerzo de 1 a 5")
            continue
        new = (ebitda + (lv.get("ebitda_delta") or 0)) * (multiple + (lv.get("multiple_delta") or 0))
        impact = new - base
        rows.append({"name": lv["name"], "value_impact": round(impact, 2), "effort": e,
                     "impact_per_effort": round(impact / e, 2), "months": lv.get("months"),
                     "evidence": lv.get("evidence") or "sin dato"})
    if errors:
        return {"errors": errors}
    rows.sort(key=lambda r: -r["impact_per_effort"])
    return {"base_value": round(base, 2), "levers": rows[:cfg["top_n"]], "not_shown": [r["name"] for r in rows[cfg["top_n"]:]],
            "note": "Cada palanca se valora sola frente a la base; no se suman porque se solapan"}


def seller_net_proceeds(*, enterprise_value: Optional[float], net_debt: Optional[float], options: list[dict]) -> dict:
    """options: [{name, transaction_costs, taxable_gain_basis, tax_rate, escrow?, deferred?, earnout_expected?}].
    tax_rate and the gain basis come from the seller's tax adviser; Succed applies them, it does not choose them."""
    if enterprise_value is None or net_debt is None:
        return {"missing": [k for k, v in (("enterprise_value", enterprise_value), ("net_debt", net_debt)) if v is None]}
    equity = enterprise_value - net_debt
    rows, errors = [], []
    for o in options:
        miss = [k for k in ("name", "transaction_costs", "taxable_gain_basis", "tax_rate") if o.get(k) is None]
        if miss:
            errors.append(f"{o.get('name', '?')}: falta {miss}")
            continue
        gain = max(0.0, equity - o["transaction_costs"] - o["taxable_gain_basis"])
        tax = gain * o["tax_rate"]
        later = (o.get("escrow") or 0) + (o.get("deferred") or 0)
        net_total = equity - o["transaction_costs"] - tax + (o.get("earnout_expected") or 0)
        rows.append({"name": o["name"], "equity_price": round(equity, 2), "tax": round(tax, 2),
                     "net_total": round(net_total, 2), "cash_at_close": round(net_total - later - (o.get("earnout_expected") or 0), 2),
                     "paid_later": round(later, 2), "earnout_expected": o.get("earnout_expected") or 0})
    if errors:
        return {"errors": errors}
    rows.sort(key=lambda r: -r["net_total"])
    return {"options": rows, "difference_best_vs_worst": round(rows[0]["net_total"] - rows[-1]["net_total"], 2) if rows else None,
            "caveat": "Los tipos y la base imponible los fija el asesor fiscal del vendedor; esto no es asesoría fiscal"}


def mandate_card(th: Thesis) -> dict:
    """What an owner sees about a buyer before approving access: no name, budget in a band."""
    cfg = config.load("marketplace/deal_fit_v1")["disclosure"]
    budget = th.equity_budget_usd_m
    return {"buyer_type": th.buyer_type, "sectors": th.sectors, "geographies": th.geographies,
            "transaction_types": th.transaction_types, "kyc_verified": bool(th.kyc_verified),
            "equity_budget_band": disclosure._band(budget, cfg["revenue_bands_usd_m"]) if budget is not None else None,
            "ebitda_range_usd_m": list(th.ebitda_usd_m)}


def buyer_demand(store: Store, sector: str, country: Optional[str] = None) -> dict:
    """How many saved buyer theses look at this sector (and country), by buyer type. Counts only real theses."""
    with store.conn() as c:
        rows = c.execute("SELECT body FROM theses").fetchall()
    theses = [Thesis.model_validate_json(r[0]) for r in rows]
    s = sector.lower()
    hits = [t for t in theses if any(s == x.lower() for x in t.sectors)
            and (country is None or not t.geographies or country.upper() in [g.upper() for g in t.geographies])]
    by_type: dict[str, int] = {}
    for t in hits:
        by_type[t.buyer_type] = by_type.get(t.buyer_type, 0) + 1
    return {"sector": sector, "country": country, "buyers": len(hits), "of_total": len(theses), "by_buyer_type": by_type,
            "kyc_verified": sum(1 for t in hits if t.kyc_verified),
            "note": "Cuenta tesis guardadas en Succed, no una base externa"}


def listing_metrics(store: Store, company_id: str, today: str) -> dict:
    disclosure._ensure(store)
    with store.conn() as c:
        rows = c.execute("SELECT status, requested_at FROM access_requests WHERE company_id=?", (company_id,)).fetchall()
    if not rows:
        return {"company_id": company_id, "access_requests": 0}
    first = min(r[1] for r in rows)[:10]
    counts: dict[str, int] = {}
    for st, _ in rows:
        counts[st] = counts.get(st, 0) + 1
    return {"company_id": company_id, "access_requests": len(rows), "by_status": counts,
            "first_request": first, "days_since_first_request": (date.fromisoformat(today) - date.fromisoformat(first)).days}
