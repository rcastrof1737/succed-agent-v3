"""Money questions from the buyer skills: capacity, cash, working capital, net debt, coverage, stress."""
from __future__ import annotations

import math
from typing import Optional

from .. import config
from ..debt_capacity import annuity_factor

CFG = "buyer_kit/kit_v1"


def _missing(**kw) -> list[str]:
    return [k for k, v in kw.items() if v is None]


# ------------------------------------------------------------------ capacidad-de-compra
def purchase_capacity(*, savings: Optional[float], personal_buffer: Optional[float], deal_costs: Optional[float],
                      opening_cash: Optional[float], ebitda: Optional[float], maintenance_capex: Optional[float],
                      buyer_salary: Optional[float], loan_rate: Optional[float], loan_years: Optional[float],
                      estimated_tax: Optional[float] = None, tax_rate: Optional[float] = None,
                      salary_already_in_costs: bool = False, seller_deferred: float = 0.0,
                      seller_deferred_years: Optional[float] = None, dscr: Optional[float] = None) -> dict:
    """Maximum price a buyer can pay in three EBITDA scenarios (0%, -15%, -30%)."""
    miss = _missing(savings=savings, personal_buffer=personal_buffer, deal_costs=deal_costs, opening_cash=opening_cash,
                    ebitda=ebitda, maintenance_capex=maintenance_capex, loan_rate=loan_rate, loan_years=loan_years)
    if not salary_already_in_costs and buyer_salary is None:
        miss.append("buyer_salary")
    if estimated_tax is None and tax_rate is None:
        miss.append("estimated_tax or tax_rate")
    if miss:
        return {"missing": miss, "note": "Pide estos datos; no se rellenan con medias."}
    cfg = config.load(CFG)["capacity"]
    dscr = dscr or cfg["dscr"]
    equity = savings - personal_buffer - deal_costs - opening_cash
    warnings = []
    if equity <= 0:
        warnings.append("La aportación real es cero o negativa: el ahorro no cubre colchón, gastos y caja inicial")
    deferred_payment = seller_deferred / seller_deferred_years if seller_deferred and seller_deferred_years else 0.0
    if seller_deferred and not seller_deferred_years:
        warnings.append("Pago aplazado sin plazo: no se ha restado su cuota de la caja; pide el calendario")
    rows = []
    for h in cfg["ebitda_haircuts"]:
        e = ebitda * (1 - h)
        salary = 0.0 if salary_already_in_costs else buyer_salary
        tax = estimated_tax * (1 - h) if estimated_tax is not None else max(0.0, (e - maintenance_capex - salary) * tax_rate)
        cash = e - tax - maintenance_capex - salary
        max_service = max(0.0, cash / dscr - deferred_payment)
        loan = max_service / annuity_factor(loan_rate, loan_years)
        rows.append({"scenario": f"EBITDA -{int(h * 100)}%" if h else "EBITDA base", "ebitda": round(e, 2),
                     "cash_for_debt": round(cash, 2), "max_annual_service": round(max_service, 2),
                     "equity": round(equity, 2), "loan": round(loan, 2), "seller_deferred": round(seller_deferred, 2),
                     "max_price": round(max(0.0, equity) + loan + seller_deferred, 2)})
    return {"scenarios": rows, "dscr_used": dscr, "warnings": warnings,
            "assumptions": [f"Cobertura {dscr} es un umbral de trabajo; cada banco usa el suyo",
                            "Impuesto estimado: lo confirma un asesor fiscal"]}


# ------------------------------------------------------------------ de-ebitda-a-caja
def cash_bridge(years: list[dict]) -> dict:
    """years: [{year, ebitda_normalized, maintenance_capex, nwc_change, tax, other_payments, depreciation?}]."""
    need = ("year", "ebitda_normalized", "maintenance_capex", "nwc_change", "tax", "other_payments")
    out, warnings, missing = [], [], []
    for y in years:
        m = [k for k in need if y.get(k) is None]
        if m:
            missing.append({"year": y.get("year"), "missing": m})
            continue
        cash = y["ebitda_normalized"] - y["maintenance_capex"] - y["nwc_change"] - y["tax"] - y["other_payments"]
        conv = 100 * cash / y["ebitda_normalized"] if y["ebitda_normalized"] else None
        out.append({"year": y["year"], "ebitda_normalized": y["ebitda_normalized"],
                    "maintenance_capex": -y["maintenance_capex"], "nwc_change": -y["nwc_change"], "tax": -y["tax"],
                    "other_payments": -y["other_payments"], "cash_for_debt": round(cash, 2),
                    "conversion_pct": round(conv, 1) if conv is not None else None})
        dep = y.get("depreciation")
        if dep and y["maintenance_capex"] < 0.5 * dep:
            warnings.append(f"{y['year']}: inversión de reposición menor que la mitad de la amortización; "
                            "la cifra histórica puede engañar. Pide edad y precio de cada máquina")
    if missing:
        return {"missing": missing, "years": out}
    avg = round(sum(r["cash_for_debt"] for r in out) / len(out), 2) if out else None
    totals = {k: sum(abs(r[k]) for r in out) for k in ("maintenance_capex", "nwc_change", "tax", "other_payments")}
    top2 = sorted(totals, key=totals.get, reverse=True)[:2]
    return {"years": out, "average_cash_for_debt": avg, "heaviest_items": top2, "warnings": warnings,
            "assumptions": ["Impuesto estimado: lo confirma un asesor fiscal"]}


# ------------------------------------------------------------------ circulante
def working_capital(months: list[dict], growth: Optional[float] = None) -> dict:
    """months: [{month, receivables, inventory, payables, other_operating_liabilities,
    sales_incl_vat?, cogs?, purchases_incl_vat?}] (monthly flows for days)."""
    cfg = config.load(CFG)["working_capital"]
    growth = cfg["growth_test"] if growth is None else growth
    if len(months) < cfg["min_months"]:
        return {"error": f"Con {len(months)} meses no se puede fijar un nivel normal: pide al menos "
                         f"{cfg['min_months']} (24 si el negocio es de temporada)"}
    rows = []
    for m in months:
        miss = [k for k in ("receivables", "inventory", "payables", "other_operating_liabilities") if m.get(k) is None]
        if miss:
            return {"missing": [{"month": m.get("month"), "missing": miss}]}
        nwc = m["receivables"] + m["inventory"] - m["payables"] - m["other_operating_liabilities"]
        r = {"month": m["month"], "nwc": round(nwc, 2)}
        if m.get("sales_incl_vat"):
            r["dso"] = round(m["receivables"] / m["sales_incl_vat"] * 30, 1)
        if m.get("cogs"):
            r["dio"] = round(m["inventory"] / m["cogs"] * 30, 1)
        if m.get("purchases_incl_vat"):
            r["dpo"] = round(m["payables"] / m["purchases_incl_vat"] * 30, 1)
        rows.append(r)
    last12 = rows[-12:]
    avg = sum(r["nwc"] for r in last12) / 12
    hi, lo = max(last12, key=lambda r: r["nwc"]), min(last12, key=lambda r: r["nwc"])
    last = rows[-1]
    return {"months": rows, "normal_level_12m_avg": round(avg, 2),
            "max": {"month": hi["month"], "nwc": hi["nwc"]}, "min": {"month": lo["month"], "nwc": lo["nwc"]},
            "last_vs_normal": round(last["nwc"] - avg, 2),
            "price_adjustment_note": "Si el último mes está por debajo del nivel normal, el precio baja en esa diferencia (y al revés)",
            "extra_cash_if_sales_grow": round(avg * growth, 2),
            "assumptions": [f"Crecimiento de ventas del {int(growth * 100)} % con días de cobro y pago constantes"],
            "check_for": ["proveedores sin pagar", "cobros adelantados", "existencias que ya no se venden",
                          "facturas viejas"]}


# ------------------------------------------------------------------ deuda-neta
def net_debt(items: list[dict], *, total_cash: Optional[float], restricted_cash: float = 0.0,
             operating_cash_needed: Optional[float] = None, enterprise_value: Optional[float] = None,
             balance_date: Optional[str] = None) -> dict:
    """items: [{name, amount, classification: deuda|se_discute|circulante, argument?}]."""
    cfg = config.load(CFG)["net_debt"]
    miss = _missing(total_cash=total_cash, operating_cash_needed=operating_cash_needed, balance_date=balance_date)
    if miss:
        return {"missing": miss}
    names = [i["name"] for i in items]
    dup = {n for n in names if names.count(n) > 1}
    if dup:
        return {"error": f"Partidas repetidas (una partida no puede estar en dos sitios): {sorted(dup)}"}
    bad = [i["name"] for i in items if i.get("classification") not in {"deuda", "se_discute", "circulante"}]
    if bad:
        return {"error": f"Clasificación no válida en {bad}: usa deuda, se_discute o circulante"}
    debt = sum(i["amount"] for i in items if i["classification"] == "deuda")
    disputed = sum(i["amount"] for i in items if i["classification"] == "se_discute")
    free_cash = max(0.0, total_cash - restricted_cash - operating_cash_needed)
    nd_low, nd_high = debt - free_cash, debt + disputed - free_cash
    reviewed = {i["name"] for i in items}
    out = {"balance_date": balance_date, "debt": round(debt, 2), "disputed": round(disputed, 2),
           "free_cash": round(free_cash, 2),
           "net_debt_buyer_view": round(nd_high, 2), "net_debt_seller_view": round(nd_low, 2),
           "not_reviewed": [f for f in cfg["forgotten_items"] if f not in reviewed],
           "in_working_capital": [i["name"] for i in items if i["classification"] == "circulante"],
           "disputed_items": [{k: i.get(k) for k in ("name", "amount", "argument")} for i in items
                              if i["classification"] == "se_discute"],
           "rule": "Las partidas en 'circulante' no restan aquí: van al ajuste de circulante, nunca a los dos sitios"}
    if enterprise_value is not None:
        out["equity_price_buyer_view"] = round(enterprise_value - nd_high, 2)
        out["equity_price_seller_view"] = round(enterprise_value - nd_low, 2)
    return out


# ------------------------------------------------------------------ cobertura-de-deuda
def _schedule(loan: dict, horizon: int) -> list[dict]:
    p, r, yrs, grace = loan["principal"], loan["rate"], loan["years"], loan.get("grace_years", 0)
    rows, bal = [], p
    pay = p * annuity_factor(r, yrs - grace) if yrs - grace > 0 else 0
    for t in range(1, horizon + 1):
        interest = bal * r
        principal = 0.0 if t <= grace or bal <= 1e-9 else min(bal, pay - interest)
        bal -= principal
        rows.append({"year": t, "interest": interest, "principal": principal, "balance": max(bal, 0.0)})
    return rows


def debt_coverage(loans: list[dict], cash_for_debt: list[float]) -> dict:
    """loans: [{name, principal, rate, years, grace_years?, kind: banco|vendedor|existente}];
    cash_for_debt: cash after tax and maintenance capex for years 1..N (never raw EBITDA)."""
    cfg = config.load(CFG)["coverage"]
    if not loans or not cash_for_debt:
        return {"missing": ["loans", "cash_for_debt"]}
    n = len(cash_for_debt)

    def run(ls):
        sched = {l["name"]: _schedule(l, n) for l in ls}
        years = []
        for t in range(n):
            service = sum(s[t]["interest"] + s[t]["principal"] for s in sched.values())
            cov = cash_for_debt[t] / service if service else None
            colour = None if cov is None else "verde" if cov >= cfg["green"] - 1e-9 else "ambar" if cov >= cfg["amber"] - 1e-9 else "rojo"
            years.append({"year": t + 1, "cash_for_debt": cash_for_debt[t], "debt_service": round(service, 2),
                          "coverage": round(cov, 2) if cov else None, "colour": colour, "_raw": cov})
        return years

    years = run(loans)
    for y in years:
        y.pop("_raw")
    valid = [y for y in years if y["coverage"] is not None]
    weakest = min(valid, key=lambda y: y["coverage"]) if valid else None
    bank = [l for l in loans if l.get("kind") == "banco"]
    max_bank = None
    if bank:
        lo, hi = 0.0, 3.0
        for _ in range(40):
            mid = (lo + hi) / 2
            scaled = [dict(l, principal=l["principal"] * mid) if l.get("kind") == "banco" else l for l in loans]
            ok = all(y["_raw"] is None or y["_raw"] >= cfg["green"] for y in run(scaled))   # unrounded
            lo, hi = (mid, hi) if ok else (lo, mid)
        max_bank = math.floor(sum(l["principal"] for l in bank) * lo * 100) / 100   # floor: never round into amber

    def min_cov(ls):
        v = [y["_raw"] for y in run(ls) if y["_raw"] is not None]
        return round(min(v), 2) if v else None

    levers = {}
    if bank:
        levers["mas_plazo_2_anos"] = min_cov([dict(l, years=l["years"] + 2) if l.get("kind") == "banco" else l for l in loans])
        levers["menos_precio_10pct_deuda_banco"] = min_cov(
            [dict(l, principal=l["principal"] * 0.9) if l.get("kind") == "banco" else l for l in loans])
        moved = sum(l["principal"] for l in bank) * 0.10
        levers["mas_aplazado_10pct_al_vendedor_con_2_anos_carencia"] = min_cov(
            [dict(l, principal=l["principal"] * 0.9) if l.get("kind") == "banco" else l for l in loans]
            + [{"name": "aplazado_extra", "principal": moved, "rate": 0.0, "years": 5, "grace_years": 2, "kind": "vendedor"}])
    return {"years": years, "weakest_year": weakest, "max_bank_debt_all_green": max_bank,
            "levers_min_coverage": levers,
            "legal_note": "La empresa comprada no puede avalar ni financiar su propia compra (asistencia financiera): que lo revise un abogado"}


# ------------------------------------------------------------------ prueba-de-estres
def stress_test(*, monthly_sales: Optional[float], gross_margin_pct: Optional[float], fixed_costs: Optional[float],
                dso_days: Optional[float], opening_cash: Optional[float], debt_service: Optional[float],
                maintenance_capex: float = 0.0, top_customer_pct: Optional[float] = None,
                floating_debt: float = 0.0, unplanned_capex: Optional[float] = None,
                combined: Optional[list[str]] = None, months: Optional[int] = None) -> dict:
    """24-month cash test. All flows monthly. Each shock alone, then two together, then the break point."""
    miss = _missing(monthly_sales=monthly_sales, gross_margin_pct=gross_margin_pct, fixed_costs=fixed_costs,
                    dso_days=dso_days, opening_cash=opening_cash, debt_service=debt_service)
    if miss:
        return {"missing": miss}
    cfg = config.load(CFG)["stress"]
    months = months or cfg["months"]

    def simulate(shock: dict) -> dict:
        sales = monthly_sales * shock.get("sales_factor", 1.0)
        if shock.get("lose_top_customer"):
            sales *= 1 - (top_customer_pct or 0) / 100
        gm = (gross_margin_pct + shock.get("gross_margin_pts", 0)) / 100
        dso = dso_days + shock.get("dso_extra_days", 0)
        extra_interest = floating_debt * shock.get("rate_extra", 0) / 12
        cash, ar_prev = opening_cash, monthly_sales * dso_days / 30
        low = (cash, 0)
        for t in range(1, months + 1):
            ar = sales * dso / 30
            one_off = (unplanned_capex or 0.0) if shock.get("unplanned_capex_month") == t else 0.0
            capex = maintenance_capex + one_off
            cash += sales * gm - fixed_costs - capex - debt_service - extra_interest - (ar - ar_prev)
            ar_prev = ar
            if cash < low[0]:
                low = (cash, t)
        return {"min_cash": round(low[0], 2), "month_of_min": low[1], "ends_with": round(cash, 2)}

    out, skipped = {"base": simulate({})}, []
    for name, shock in cfg["shocks"].items():
        if name == "pierde_cliente_mayor" and top_customer_pct is None:
            skipped.append(f"{name}: falta el peso del cliente mayor")
            continue
        if name == "tipo_mas_2pp" and not floating_debt:
            skipped.append(f"{name}: no hay deuda a tipo variable")
            continue
        if name == "maquina_imprevista" and not unplanned_capex:
            skipped.append(f"{name}: falta el coste de la máquina")
            continue
        out[name] = simulate(shock)
    combo = combined or cfg["combined_default"]
    merged: dict = {}
    for c in combo:
        merged.update(cfg["shocks"][c])
    out["combinado:" + "+".join(combo)] = simulate(merged)
    # break point: monthly operating cash = debt service (steady state, base margin)
    room = monthly_sales * gross_margin_pct / 100 - fixed_costs - maintenance_capex
    breakpoint = (room - debt_service) / (monthly_sales * gross_margin_pct / 100) if monthly_sales and gross_margin_pct else None
    worst = min((k for k in out if k != "base"), key=lambda k: out[k]["min_cash"], default=None)
    base_covers = breakpoint is not None and breakpoint >= 0
    return {"shocks": out, "worst_shock": worst, "skipped": skipped, "base_covers_debt": base_covers,
            "break_point_sales_drop_pct": round(100 * breakpoint, 1) if base_covers else None,
            "headline": (f"Las ventas pueden caer un {round(100 * breakpoint, 1)} % antes de no pagar la cuota" if base_covers
                         else "El caso base ya no paga la cuota: hace falta menos deuda, más plazo o menos precio"),
            "note": "Empieza por el peor resultado. Si hay aval personal, que un abogado diga qué patrimonio queda expuesto",
            "assumptions": [f"Combinación por defecto {combo}: el comprador debe elegir los dos golpes más probables"]}
