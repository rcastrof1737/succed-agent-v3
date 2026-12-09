"""Deal structuring: how a specific buyer can pay a specific seller (new in v0.3; neither donor does this).

For one asking price, economic EBITDA, country and buyer equity budget, build candidate structures:
  A. bank debt + equity at the ask
  B. A + seller note (on standby for the first years)
  C. B + earn-out that moves the part of the ask above the buyer's bid ceiling into contingent consideration
  D. C + seller rollover (the seller keeps a minority stake)
Each is run through deal_model (sources & uses, deleveraging, IRR/MOIC) and checked against debt-service
coverage, the buyer's equity budget and the minimum IRR. Results are ranked: feasible first, then by how much of
the seller's ask is paid in cash at close, then by buyer IRR.

All terms come from config/marketplace/structuring_v1.yaml and are ILLUSTRATIVE assumptions per country.
Output is decision support for an LOI draft, which still goes through create_draft and human approval.
"""
from __future__ import annotations

from dataclasses import replace
from typing import Optional

from . import config, deal_model as dm
from .debt_capacity import annuity_factor

CFG = "marketplace/structuring_v1"


def _evaluate(name: str, e: float, close_price: float, senior: float, note: float, earnout: float, rollover: float,
              ask: float, cash_for_debt: float, equity_budget: Optional[float], c: dict, country: str,
              base: dm.Deal) -> dict:
    sr = c["senior"]["rate"].get(country, 0.12)
    sy, nt = c["senior"]["years"], c["seller_note"]
    standby = nt["standby_years"]
    service_y1 = senior * annuity_factor(sr, sy) + (0 if standby else note * annuity_factor(nt["rate"], nt["years"]))
    service_after = senior * annuity_factor(sr, sy) + note * annuity_factor(nt["rate"], max(nt["years"] - standby, 1))
    dscr_y1 = cash_for_debt / service_y1 if service_y1 else None
    dscr_after = cash_for_debt / service_after if service_after else None
    d = replace(base, entry_multiple=round(close_price / e, 4), senior_debt_x=senior / e, seller_note_x=note / e,
                senior_rate=sr, seller_rate=nt["rate"], fees_pct_ev=c["fees_pct_ev"],
                earnout_usd_m=earnout, earnout_year=c["earnout"]["year"],
                earnout_probability=c["earnout"]["probability"], seller_rollover_pct=rollover,
                seller_note_standby_years=standby if note else 0)
    try:
        r = dm.run(d)
    except ValueError as ex:
        return {"structure": name, "feasible": False, "why_not": [str(ex)]}
    su = r["sources_uses"]
    cheque = su["buyer_equity_cheque"]
    why = []
    if dscr_y1 is not None and dscr_y1 < c["dscr_target"] - 1e-6:
        why.append(f"Year-1 debt-service coverage {dscr_y1:.2f} < {c['dscr_target']}")
    if dscr_after is not None and dscr_after < c["dscr_target"] - 1e-6:
        why.append(f"Coverage once the seller note is paid {dscr_after:.2f} < {c['dscr_target']}")
    if equity_budget is not None and cheque > equity_budget + 1e-9:
        why.append(f"Equity cheque US${cheque:.2f}M exceeds the buyer's budget US${equity_budget:.2f}M")
    if r["irr_pct"] / 100 < c["min_buyer_irr"]:
        why.append(f"Buyer IRR {r['irr_pct']}% < minimum {100 * c['min_buyer_irr']:.0f}%")
    seller_cash = close_price - note - su["seller_rollover_value"]
    return {
        "structure": name, "feasible": not why, "why_not": why,
        "seller": {"headline_value_usd_m": round(close_price + earnout, 2), "cash_at_close_usd_m": round(seller_cash, 2),
                   "cash_at_close_pct_of_ask": round(100 * seller_cash / ask, 1), "seller_note_usd_m": round(note, 2),
                   "earnout_usd_m": round(earnout, 2), "rollover_value_usd_m": su["seller_rollover_value"]},
        "buyer": {"closing_price_usd_m": round(close_price, 2), "senior_debt_usd_m": round(senior, 2),
                  "equity_cheque_usd_m": cheque, "irr_pct": r["irr_pct"], "moic": r["moic"],
                  "dscr_year1": round(dscr_y1, 2) if dscr_y1 else None,
                  "dscr_after_standby": round(dscr_after, 2) if dscr_after else None},
        "flags": r["flags"],
    }


def options(asking_price_usd_m: float, economic_ebitda_usd_m: float, country: str, *,
            buyer_equity_budget_usd_m: Optional[float] = None, maintenance_capex_usd_m: float = 0.0,
            operator_salary_usd_m: float = 0.0, ebitda_growth: float = 0.06, fcf_conversion: float = 0.60,
            transaction_type: str = "sell_100", stake_for_sale_pct: Optional[float] = None) -> dict:
    """Candidate structures for one buyer and one seller. economic EBITDA already deducts the operator's salary."""
    c = config.load(CFG)
    country = country.upper()
    e, ask = economic_ebitda_usd_m, asking_price_usd_m
    if transaction_type == "growth_capital":
        return {"structures": [], "recommended": None,
                "note": "Growth-capital raise: a minority investment, not a search-fund control acquisition. Not modelled."}
    if not e or e <= 0 or not ask or ask <= 0:
        return {"error": "asking price and economic EBITDA must be positive"}
    cash_for_debt = e - operator_salary_usd_m - maintenance_capex_usd_m
    if cash_for_debt <= 0:
        return {"structures": [], "recommended": None, "note": "No cash available for debt service"}
    sr, sy = c["senior"]["rate"].get(country, 0.12), c["senior"]["years"]
    nt = c["seller_note"]
    note_ann = annuity_factor(nt["rate"], max(nt["years"] - nt["standby_years"], 1))
    max_service = cash_for_debt / c["dscr_target"]

    def senior_for(note: float) -> float:
        """Senior debt that still leaves coverage once the seller note amortizes after its standby years."""
        room = max(0.0, max_service - note * note_ann)
        return min(c["senior"]["max_x_ebitda"].get(country, 2.0) * e, room / annuity_factor(sr, sy))

    senior_max = senior_for(0.0)
    base = dm.Deal(entry_ebitda_usd_m=e, entry_multiple=ask / e, ebitda_growth=ebitda_growth,
                   fcf_conversion=fcf_conversion, target_irr=c["target_buyer_irr"])
    note = nt["max_pct_price"] * ask
    senior_note = senior_for(note)
    # the part of the ask a buyer can pay at the target IRR with the bank + seller-note package
    ceiling_x = dm.bid_ceiling(replace(base, senior_debt_x=senior_note / e, seller_note_x=note / e, senior_rate=sr,
                                       seller_rate=nt["rate"], seller_note_standby_years=nt["standby_years"]))
    ceiling_price = ceiling_x * e if ceiling_x else None
    gap = max(0.0, ask - ceiling_price) if ceiling_price else 0.0
    earnout = min(gap, c["earnout"]["max_pct_price"] * ask)
    close_c = ask - earnout
    note_c = nt["max_pct_price"] * close_c
    rollover = c["rollover"]["pct_equity"]
    notes = []
    if transaction_type == "sell_stake":
        if not stake_for_sale_pct or stake_for_sale_pct < 51:
            return {"structures": [], "recommended": None,
                    "note": "Seller offers a minority stake: a search fund needs control (51%+). Not modelled."}
        rollover = max(rollover, 1 - stake_for_sale_pct / 100)
        notes.append(f"Seller keeps {100 * rollover:.0f}% of equity (stake for sale {stake_for_sale_pct:.0f}%)")
    args = dict(e=e, ask=ask, cash_for_debt=cash_for_debt, equity_budget=buyer_equity_budget_usd_m, c=c,
                country=country, base=base)
    cands = [
        _evaluate("A. Bank debt + equity", close_price=ask, senior=min(senior_max, ask), note=0.0, earnout=0.0,
                  rollover=0.0 if transaction_type != "sell_stake" else rollover, **args),
        _evaluate("B. + seller note", close_price=ask, senior=min(senior_note, ask - note), note=note, earnout=0.0,
                  rollover=0.0 if transaction_type != "sell_stake" else rollover, **args),
        _evaluate("C. + earn-out", close_price=close_c, senior=min(senior_for(note_c), close_c - note_c), note=note_c,
                  earnout=earnout, rollover=0.0 if transaction_type != "sell_stake" else rollover, **args),
        _evaluate("D. + seller rollover", close_price=close_c, senior=min(senior_for(note_c), close_c - note_c), note=note_c,
                  earnout=earnout, rollover=rollover, **args),
    ]
    ranked = sorted(cands, key=lambda s: (not s["feasible"], -s.get("seller", {}).get("cash_at_close_usd_m", 0),
                                          -s.get("buyer", {}).get("irr_pct", -100)))
    rec = next((s for s in ranked if s["feasible"]), None)
    if not rec:
        notes.append("No structure closes at this ask with these terms: negotiate price, raise equity or extend terms")
    if earnout and ceiling_price:
        notes.append(f"Buyer bid ceiling at {100 * c['target_buyer_irr']:.0f}% IRR: US${ceiling_price:.2f}M "
                     f"({ceiling_x}x); US${earnout:.2f}M of the ask moved to an earn-out in candidates C and D")
    return {"asking_price_usd_m": ask, "economic_ebitda_usd_m": e, "country": country,
            "senior_capacity_usd_m": round(senior_max, 2), "bid_ceiling_usd_m": round(ceiling_price, 2) if ceiling_price else None,
            "structures": ranked, "recommended": rec["structure"] if rec else None, "notes": notes,
            "config_version": c["version"],
            "assumptions_note": "Rates, leverage caps, earn-out probability and rollover are illustrative per-country "
                                "assumptions (config); a lender, counsel and the IC set real terms"}
