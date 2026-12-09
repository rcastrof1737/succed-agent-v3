"""Deal Fit: can THIS searcher buy THIS company at a price and with a structure that works for both sides?

Complements the Fit Index (thesis and quality fit, scoring/fit.py, weights unchanged). Deal Fit adds:
- price fit: the ask against the triangulated value range (valuation.py)
- structure fit: whether a structure closes within the buyer's equity budget, coverage and IRR (structuring.py)
- mandate fit: transaction type vs. the buyer's mandate, KYC (Deale buyer profile + Adquiere KYC, fused)
- verification: how the financials were verified (Adquiere tax-authority data, Deale registry ID)
Weights: config/marketplace/deal_fit_v1.yaml. Decision support only; partners decide.
"""
from __future__ import annotations

from typing import Optional

from . import config, structuring, valuation
from .models import CompanyProfile, Thesis

CFG = "marketplace/deal_fit_v1"


def evaluate(th: Thesis, c: CompanyProfile, economic_ebitda_usd_m: Optional[float] = None, *,
             maintenance_capex_usd_m: Optional[float] = None, ebitda_growth: float = 0.06,
             fcf_conversion: float = 0.60) -> dict:
    cfg = config.load(CFG)
    w = cfg["weights"]
    e = economic_ebitda_usd_m if economic_ebitda_usd_m is not None else c.ebitda_usd_m
    capex = maintenance_capex_usd_m
    if capex is None:
        capex = (c.capex_pct_revenue or 0) / 100 * (c.revenue_usd_m or 0)
    knockouts, warnings, parts = [], [], {}
    if economic_ebitda_usd_m is None:
        warnings.append("Using reported EBITDA: run economic_ebitda first (price on economic EBITDA)")

    # mandate
    m = 100.0
    if c.transaction_type not in th.transaction_types:
        knockouts.append(f"Seller wants '{c.transaction_type}', outside the buyer's mandate {th.transaction_types}")
        m = 0.0
    if c.transaction_type == "sell_stake" and (c.stake_for_sale_pct or 0) < 51:
        knockouts.append("Minority stake for sale: a search fund needs control (51%+)")
        m = 0.0
    if not th.kyc_verified:
        warnings.append("Buyer KYC not verified: no data-room access until a person verifies it")
        m = min(m, 60.0)
    if th.equity_budget_usd_m is None:
        warnings.append("No equity budget on the mandate: structure fit cannot check the cheque size")
        m = min(m, 70.0)
    parts["mandate"] = m

    # verification
    v = cfg["verification_points"].get(c.financials_verified_by or "none", cfg["verification_points"]["none"])
    parts["verification"] = float(v)
    if not c.financials_verified_by:
        warnings.append("Financials unverified: request tax-authority, registry or audited figures")

    val, st = None, None
    if not e or e <= 0:
        knockouts.append("No positive EBITDA: Deal Fit needs economic EBITDA")
    elif not c.asking_price_usd_m:
        warnings.append("No asking price: price and structure fit not computed")
        parts["price"] = parts["structure"] = None
    else:
        val = valuation.triangulate(e, c.sector, c.country, ebitda_growth=ebitda_growth, fcf_conversion=fcf_conversion,
                                    maintenance_capex_usd_m=capex, asking_price_usd_m=c.asking_price_usd_m,
                                    net_debt_usd_m=c.net_debt_usd_m or 0.0)
        parts["price"] = val.get("ask", {}).get("price_fit") if "error" not in val else None
        st = structuring.options(c.asking_price_usd_m, e, c.country, buyer_equity_budget_usd_m=th.equity_budget_usd_m,
                                 maintenance_capex_usd_m=capex, ebitda_growth=ebitda_growth,
                                 fcf_conversion=fcf_conversion, transaction_type=c.transaction_type,
                                 stake_for_sale_pct=c.stake_for_sale_pct)
        rec = next((s for s in st.get("structures", []) if s.get("feasible")), None)
        if rec is None:
            parts["structure"] = 0.0
            knockouts.append("No structure closes at the ask within the buyer's budget, coverage and IRR floor")
        else:
            tgt = config.load(structuring.CFG)["target_buyer_irr"] * 100
            parts["structure"] = 100.0 if rec["buyer"]["irr_pct"] >= tgt else 60.0
            if rec["structure"].startswith(("C", "D")):
                warnings.append(f"Closes only with an earn-out ({rec['seller']['earnout_usd_m']}M): the seller must accept contingent value")

    avail = {k: x for k, x in parts.items() if x is not None}
    tot = sum(w[k] for k in avail)
    score = round(sum(avail[k] * w[k] for k in avail) / tot, 1) if tot else 0.0
    if knockouts:
        band = "no_deal"
    elif parts.get("price") is None:
        band = "needs_ask"                       # cannot judge price or structure without an asking price
    elif score >= cfg["bands"]["pursue"]:
        band = "pursue"
    elif score >= cfg["bands"]["negotiate"]:
        band = "negotiate"
    else:
        band = "pass"
    return {"searcher_id": th.searcher_id, "company_id": c.company_id, "alias": c.alias, "deal_fit": score, "band": band,
            "components": parts, "weights": w, "knockouts": knockouts, "warnings": warnings,
            "valuation": val, "structuring": st, "config_version": cfg["version"]}
