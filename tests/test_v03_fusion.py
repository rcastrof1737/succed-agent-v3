"""v0.3 acceptance contracts for the marketplace fusion (REA "Contract" step).

Each test names its source: [A] Deale behavior, [B] Adquiere behavior, [F] fusion (new in Succed), [R] regression.
Behaviors come from docs/rea/spec_cards.md (public pages only); no code, copy or data was taken from either site.
"""
import copy
import json
from pathlib import Path

import pytest

from succed import deal_fit, deal_model as dm, disclosure, mcp_server, structuring, valuation
from succed.disclosure import AccessPolicyError
from succed.models import CompanyProfile, Thesis

HYP = Path(__file__).resolve().parent.parent / "data" / "hypothetical"


def _company(**kw):
    base = dict(company_id="f-1", alias="Proyecto Alba", country="CL", sector="testing_inspection",
                business_model="testing_inspection", revenue_usd_m=14.0, ebitda_usd_m=2.89, capex_pct_revenue=2.9,
                asking_price_usd_m=15.0, transaction_type="sell_100", financials_verified_by="tax_authority",
                domain="alba.example", ownership_type="founder-owned", ownership_verified=True)
    base.update(kw)
    return CompanyProfile(**base)


def _thesis(**kw):
    base = dict(thesis_id="t-f", searcher_id="s-f", sectors=["testing_inspection"], geographies=["CL"],
                equity_budget_usd_m=6.0, kyc_verified=True)
    base.update(kw)
    return Thesis(**base)


# ------------------------------------------------------------------ [B] banded disclosure
def test_B_public_card_shows_bands_not_figures():
    card = disclosure.public_card(_company())
    flat = json.dumps(card)
    assert card["alias"] == "Proyecto Alba" and card["revenue_band"] == "over US$12.5M"
    assert card["ebitda_margin_band"] == "20–30%" and card["verified"] is True
    for secret in ("14.0", "2.89", "15.0", "alba.example"):
        assert secret not in flat                       # no exact revenue, EBITDA, ask or domain before access


# ------------------------------------------------------------------ [B]+[A] NDA, KYC, seller approves each buyer
def test_B_access_requires_nda_kyc_and_a_named_person(svc):
    c = _company()
    svc.store.upsert_company(c)
    with pytest.raises(AccessPolicyError):
        disclosure.request_access(svc.store, _thesis(), c.company_id, nda_accepted=False)
    with pytest.raises(AccessPolicyError):
        disclosure.request_access(svc.store, _thesis(kyc_verified=False), c.company_id, nda_accepted=True)
    req = disclosure.request_access(svc.store, _thesis(), c.company_id, nda_accepted=True)
    assert svc.company_for("s-f", c.company_id)["access"] == "public_card"
    with pytest.raises(AccessPolicyError):
        svc.decide_access(req["request_id"], "approved", "claude")
    svc.decide_access(req["request_id"], "approved", "Owner Rep")
    full = disclosure.profile_for(svc.store, c, "s-f")
    assert full["access"] == "approved" and full["asking_price_usd_m"] == 15.0


def test_F_no_mcp_tool_can_approve_access_or_drafts():
    names = {n for n in dir(mcp_server) if not n.startswith("_")}
    assert "decide_access" not in names and "grant_access" not in names and "approve_draft" not in names


def test_F_max_four_buyers_hold_access(svc):
    c = _company()
    svc.store.upsert_company(c)
    ids = [disclosure.request_access(svc.store, _thesis(searcher_id=f"s-{i}"), c.company_id, True)["request_id"]
           for i in range(5)]
    for rid in ids[:4]:
        svc.decide_access(rid, "approved", "Owner Rep")
    with pytest.raises(AccessPolicyError, match="max 4"):
        svc.decide_access(ids[4], "approved", "Owner Rep")
    svc.decide_access(ids[0], "revoked", "Owner Rep", "buyer withdrew")
    assert svc.decide_access(ids[4], "approved", "Owner Rep")["status"] == "approved"


# ------------------------------------------------------------------ [B]+[A] triangulated valuation
def test_B_three_methods_soccer_field_and_ask_position():
    r = valuation.triangulate(2.89, "testing_inspection", "CL", asking_price_usd_m=16.8, maintenance_capex_usd_m=0.4)
    sf = r["soccer_field"]
    assert sf["dcf"] and sf["buyer"]
    assert sf["comps"] is None and any("nothing imputed" in w for w in r["warnings"])   # never imputes
    c = r["concluded_ev_usd_m"]
    assert c["low"] <= c["mid"] <= c["high"]
    assert r["ask"]["position"] == "above range" and r["ask"]["price_fit"] < 60


def test_F_buyer_view_never_exceeds_lender_financeable_price():
    r = valuation.triangulate(2.89, "testing_inspection", "CL", maintenance_capex_usd_m=0.4)
    assert "lender-supported price US$14.22M" in r["soccer_field"]["buyer"]["basis"]
    assert max(r["soccer_field"]["buyer"][k] for k in ("low", "mid", "high")) <= 14.22


def test_F_comps_used_when_benchmark_cell_exists_with_non_us_warning():
    r = valuation.triangulate(3.0, "hvac", "MX")
    if r["soccer_field"]["comps"]:                       # only if the licensed index has the cell
        assert any("mostly US" in w for w in r["warnings"])


# ------------------------------------------------------------------ [F] structuring (neither donor does this)
def test_F_earnout_bridges_ask_above_bid_ceiling():
    o = structuring.options(16.8, 2.89, "CL", buyer_equity_budget_usd_m=7.0, maintenance_capex_usd_m=0.4)
    assert o["recommended"] == "C. + earn-out"
    rec = o["structures"][0]
    assert rec["seller"]["headline_value_usd_m"] == 16.8 and rec["seller"]["earnout_usd_m"] > 0
    assert rec["buyer"]["equity_cheque_usd_m"] <= 7.0 and rec["buyer"]["irr_pct"] >= 20
    assert rec["buyer"]["dscr_after_standby"] >= 1.25 - 1e-6
    a = next(s for s in o["structures"] if s["structure"].startswith("A"))
    assert not a["feasible"]                            # all-cash at the ask does not close


def test_F_no_structure_when_equity_budget_too_small():
    o = structuring.options(16.8, 2.89, "CL", buyer_equity_budget_usd_m=3.0, maintenance_capex_usd_m=0.4)
    assert o["recommended"] is None and any("negotiate price" in n for n in o["notes"])


def test_F_minority_stake_and_growth_capital_not_modelled_as_control_deals():
    assert structuring.options(10, 2, "MX", transaction_type="sell_stake", stake_for_sale_pct=30)["recommended"] is None
    assert structuring.options(10, 2, "MX", transaction_type="growth_capital")["structures"] == []
    majority = structuring.options(10, 2, "MX", transaction_type="sell_stake", stake_for_sale_pct=70)
    assert any("Seller keeps 30%" in n for n in majority["notes"])


def test_F_structuring_respects_country_leverage_caps():
    us = structuring.options(15, 3, "US")["senior_capacity_usd_m"]
    mx = structuring.options(15, 3, "MX")["senior_capacity_usd_m"]
    assert mx < us


# ------------------------------------------------------------------ [A]+[B]+[F] Deal Fit
def test_F_deal_fit_bands():
    pursue = deal_fit.evaluate(_thesis(), _company(), 2.89, maintenance_capex_usd_m=0.4)
    assert pursue["band"] in {"pursue", "negotiate"} and not pursue["knockouts"]
    minority = deal_fit.evaluate(_thesis(), _company(transaction_type="sell_stake", stake_for_sale_pct=30), 2.89)
    assert minority["band"] == "no_deal"
    poor = deal_fit.evaluate(_thesis(equity_budget_usd_m=2.0), _company(asking_price_usd_m=22.0), 2.89)
    assert poor["band"] == "no_deal" and any("No structure closes" in k for k in poor["knockouts"])


def test_A_mandate_transaction_type_and_B_verification_move_the_score():
    t = _thesis(transaction_types=["sell_100"])
    out = deal_fit.evaluate(t, _company(transaction_type="sell_stake", stake_for_sale_pct=80), 2.89)
    assert out["band"] == "no_deal" and out["components"]["mandate"] == 0
    v = deal_fit.evaluate(_thesis(), _company(), 2.89)["components"]["verification"]
    u = deal_fit.evaluate(_thesis(), _company(financials_verified_by=""), 2.89)["components"]["verification"]
    assert v > u


# ------------------------------------------------------------------ [F] owner protection across searchers (v0.2 finding)
def test_F_match_caps_introductions_across_searchers(svc):
    svc.import_companies(str(HYP / "companies.csv"))
    s = json.loads((HYP / "searcher.json").read_text(encoding="utf-8"))
    introduced = 0
    for i in range(6):
        a, th = copy.deepcopy(s["assessment"]), copy.deepcopy(s["thesis"])
        a["searcher_id"] = th["searcher_id"] = f"s-clone-{i}"
        th["thesis_id"] = f"t-clone-{i}"
        svc.score_searcher(a)
        svc.save_thesis(th)
        m = svc.match(f"s-clone-{i}", top_n=50)
        introduced += any(x["company_id"] == "h-01" for x in m["introduce"])
        if i >= 4:
            assert any("Owner protection" in w for h in m["hold"] if h["company_id"] == "h-01" for w in h["why"])
    assert introduced == 4


# ------------------------------------------------------------------ [R] v0.2 deal results unchanged by new terms
def test_R_new_deal_terms_default_to_v02_results():
    d = dm.Deal(entry_ebitda_usd_m=2.89, entry_multiple=6.0)
    r = dm.run(d)
    assert r["sources_uses"]["buyer_equity_cheque"] == r["sources_uses"]["equity"]
    assert r["sources_uses"]["earnout_expected_paid"] == 0
    e = dm.run(dm.Deal(entry_ebitda_usd_m=2.89, entry_multiple=6.0, earnout_usd_m=1.0, earnout_probability=0.5))
    assert e["sources_uses"]["earnout_expected_paid"] == 0.5 and e["irr_pct"] < r["irr_pct"]
    assert abs(e["attribution_check"]) < 1e-6
