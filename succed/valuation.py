"""Triangulated value range for one company: comparable multiples, DCF and the buyer's view.

Fusion source (behavior only, see docs/rea/spec_cards.md):
- Adquiere "Valora": three methods weighted into one range, shown as a soccer field, with the ask placed on it.
- Deale: DCF valuation for sellers.
- Succed (new): the "buyer" method is what a search-fund buyer can pay, the lower of the bid ceiling at a target
  IRR and the price a lender will finance. Valuation is therefore tied to a buyer, not only to the company.

Inputs are economic EBITDA (after qoe.py) and assumptions from config/marketplace/valuation_v1.yaml. Every
assumption is returned with the result. Nothing is imputed: a method without data returns None.
"""
from __future__ import annotations

from dataclasses import replace
from typing import Optional

from . import benchmarks, config, debt_capacity as debt, deal_model as dm

CFG = "marketplace/valuation_v1"


def _dcf(ebitda: float, growth: float, fcf_conversion: float, rate: float, tg: float, years: int) -> float:
    if rate <= tg:
        raise ValueError("discount rate must exceed terminal growth")
    pv, cf = 0.0, ebitda
    for t in range(1, years + 1):
        cf = cf * (1 + growth)
        pv += cf * fcf_conversion / (1 + rate) ** t
    tv = cf * (1 + tg) * fcf_conversion / (rate - tg)          # Gordon growth on the final-year cash flow
    return pv + tv / (1 + rate) ** years


def triangulate(economic_ebitda_usd_m: float, sector: str, country: str, *,
                ebitda_growth: float = 0.05, fcf_conversion: float = 0.60,
                maintenance_capex_usd_m: float = 0.0, operator_salary_usd_m: float = 0.0,
                asking_price_usd_m: Optional[float] = None, net_debt_usd_m: float = 0.0,
                deal: Optional[dict] = None, discount_rate: Optional[float] = None) -> dict:
    """Return a soccer field (low/mid/high per method), the concluded EV and equity range, and price fit.

    economic_ebitda_usd_m already deducts a market salary for the operator (qoe.py), so operator_salary_usd_m
    defaults to 0 here to avoid deducting it twice.
    """
    if economic_ebitda_usd_m is None or economic_ebitda_usd_m <= 0:
        return {"error": "economic EBITDA must be positive: use an early-stage method instead"}
    cfg = config.load(CFG)
    country = country.upper()
    e = economic_ebitda_usd_m
    warnings: list[str] = []
    methods: dict[str, Optional[dict]] = {}

    # 1. comparable multiples (never imputed)
    ev_guess = asking_price_usd_m or e * 5
    b = benchmarks.lookup(sector, ev_guess)
    if b and b.get("n"):
        f = cfg["comps"]["country_factor"].get(country, 1.0)
        methods["comps"] = {k: round(b[p] * e * f, 2) for k, p in (("low", "p25"), ("mid", "p50"), ("high", "p75"))}
        methods["comps"]["basis"] = f"{b['sub_vertical']} {b['bracket']} EV/EBITDA p25-p75, n={b['n']}"
        if country != "US":
            warnings.append(cfg["comps"]["non_us_warning"])
    else:
        methods["comps"] = None
        warnings.append("No comparable-multiple cell for this sector and size: comps method skipped (nothing imputed)")

    # 2. DCF (illustrative country discount rate unless given)
    rate = discount_rate if discount_rate is not None else cfg["dcf"]["discount_rate"].get(country)
    if rate is None:
        methods["dcf"] = None
        warnings.append(f"No discount-rate assumption for {country}: DCF skipped")
    else:
        sp, tg, yrs = cfg["dcf"]["spread"], cfg["dcf"]["terminal_growth"], cfg["dcf"]["years"]
        methods["dcf"] = {
            "low": round(_dcf(e, ebitda_growth - sp["growth_pts"], fcf_conversion, rate + sp["rate_pts"], tg, yrs), 2),
            "mid": round(_dcf(e, ebitda_growth, fcf_conversion, rate, tg, yrs), 2),
            "high": round(_dcf(e, ebitda_growth + sp["growth_pts"], fcf_conversion, rate - sp["rate_pts"], tg, yrs), 2),
            "basis": f"5-year FCF at {100 * fcf_conversion:.0f}% of EBITDA, growth {100 * ebitda_growth:.0f}%, "
                     f"discount {100 * rate:.0f}% (assumption), terminal growth {100 * tg:.0f}%"}

    # 3. buyer perspective: min(bid ceiling at target IRR, lender-financeable price)
    base = dm.Deal(entry_ebitda_usd_m=e, entry_multiple=6.0, ebitda_growth=ebitda_growth,
                   fcf_conversion=fcf_conversion, **(deal or {}))
    cap = debt.capacity(ebitda_usd_m=e, operator_salary_usd_m=operator_salary_usd_m,
                        maintenance_capex_usd_m=maintenance_capex_usd_m, country=country)
    financeable = cap.get("supported_price_usd_m")
    buyer = {}
    for k, irr in cfg["buyer"]["irr_targets"].items():
        ceiling = dm.bid_ceiling(replace(base, target_irr=irr))
        p = ceiling * e if ceiling else None
        if p is not None and financeable is not None:
            p = min(p, financeable)
        buyer[k] = round(p, 2) if p is not None else None
    if all(v is not None for v in buyer.values()):
        buyer["basis"] = (f"lower of bid ceiling at {', '.join(f'{100 * v:.0f}%' for v in cfg['buyer']['irr_targets'].values())} "
                          f"IRR and lender-supported price US${financeable}M")
        methods["buyer"] = buyer
    else:
        methods["buyer"] = None
        warnings.append("Buyer view unavailable: no entry multiple reaches the IRR target, or no cash for debt")

    # concluded range: weighted over available methods
    w = {k: cfg["weights"][k] for k, v in methods.items() if v}
    if not w:
        return {"error": "no valuation method returned a value", "warnings": warnings}
    tot = sum(w.values())
    concluded = {k: round(sum(methods[m][k] * w[m] for m in w) / tot, 2) for k in ("low", "mid", "high")}
    lo, hi = min(concluded.values()), max(concluded.values())
    concluded["low"], concluded["high"] = lo, hi
    equity = {k: round(v - net_debt_usd_m, 2) for k, v in concluded.items()}
    out = {"economic_ebitda_usd_m": e, "soccer_field": methods,
           "weights_used": {k: round(v / tot, 2) for k, v in w.items()},
           "concluded_ev_usd_m": concluded, "concluded_equity_usd_m": equity,
           "implied_multiple": {k: round(v / e, 2) for k, v in concluded.items()},
           "config_version": cfg["version"], "warnings": warnings,
           "assumptions_note": "Discount rates, weights and IRR targets are modelling assumptions (config), not market data"}
    if asking_price_usd_m:
        out["ask"] = price_fit(asking_price_usd_m, concluded, cfg)
    return out


def price_fit(ask: float, concluded: dict, cfg: Optional[dict] = None) -> dict:
    cfg = cfg or config.load(CFG)
    pf = cfg["price_fit"]
    mid, hi = concluded["mid"], concluded["high"]
    if ask <= mid:
        score = 100.0
    elif ask <= hi:
        score = 100 - (100 - pf["at_high"]) * (ask - mid) / max(hi - mid, 1e-9)
    else:
        zero = hi * pf["zero_at_high_times"]
        score = max(0.0, pf["at_high"] * (zero - ask) / max(zero - hi, 1e-9))
    pos = ("below range" if ask < concluded["low"] else "within range, at or below midpoint" if ask <= mid
           else "within range, above midpoint" if ask <= hi else "above range")
    return {"asking_price_usd_m": ask, "position": pos, "price_fit": round(score, 1),
            "gap_to_mid_usd_m": round(ask - mid, 2)}
