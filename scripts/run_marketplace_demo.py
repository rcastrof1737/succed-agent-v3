"""v0.3 marketplace demo on HYPOTHETICAL data: public cards, access, valuation, structuring and Deal Fit.

python scripts/run_marketplace_demo.py  ->  docs/proof-run/marketplace.md
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from succed.service import Service  # noqa: E402

HYP = ROOT / "data" / "hypothetical"


def main() -> Path:
    svc = Service(Path(tempfile.mkdtemp()) / "mk.db")
    svc.import_companies(str(HYP / "companies.csv"))
    s = json.loads((HYP / "searcher.json").read_text(encoding="utf-8"))
    mk = json.loads((HYP / "marketplace.json").read_text(encoding="utf-8"))
    svc.score_searcher(s["assessment"])
    svc.save_thesis({**s["thesis"], **{k: v for k, v in mk["mandate"].items() if k != "searcher_id"}})
    L = ["# Marketplace demo (v0.3) on HYPOTHETICAL data", "",
         "Fictitious companies and buyer. All deal terms are illustrative assumptions from `config/marketplace/`.",
         f"Buyer mandate: equity budget US${mk['mandate']['equity_budget_usd_m']}M, KYC verified, control deals only.", ""]
    for li in mk["listings"]:
        c = svc.store.company(li["company_id"])
        upd = {k: v for k, v in li.items() if k in {"asking_price_usd_m", "transaction_type", "financials_verified_by",
                                                     "stake_for_sale_pct"}}
        svc.upsert_company({**c.model_dump(), **upd})
        card = svc.public_card(c.company_id)
        req = svc.request_access("s-101", c.company_id, nda_accepted=True)
        before = svc.company_for("s-101", c.company_id)["access"]
        svc.decide_access(req["request_id"], "approved", "Owner Rep (hypothetical)")
        after = svc.company_for("s-101", c.company_id)["access"]
        r = svc.deal_fit("s-101", c.company_id, li["economic_ebitda_usd_m"],
                         maintenance_capex_usd_m=li["maintenance_capex_usd_m"])
        L += [f"## {c.alias} ({c.company_id}): {li['why']}", "",
              f"- Public card: `{json.dumps(card, ensure_ascii=False)}`",
              f"- Access: before approval `{before}`, after a named person approved `{after}`",
              f"- **Deal Fit {r['deal_fit']} → {r['band']}** · components {r['components']}"]
        if r["knockouts"]:
            L.append(f"- Knock-outs: {'; '.join(r['knockouts'])}")
        val = r.get("valuation") or {}
        if val and "error" not in val:
            ce = val["concluded_ev_usd_m"]
            L.append(f"- Value range US${ce['low']}M–{ce['high']}M (mid {ce['mid']}M, {val['implied_multiple']['mid']}x); "
                     f"ask {val['ask']['position']}, price fit {val['ask']['price_fit']}")
        st = r.get("structuring") or {}
        if st.get("structures"):
            L += ["", "| Structure | Closes? | Seller headline | Seller cash at close | Buyer equity | Buyer IRR | Why not |",
                  "|---|---|---|---|---|---|---|"]
            for x in st["structures"]:
                L.append(f"| {x['structure']} | {'yes' if x['feasible'] else 'no'} | {x['seller']['headline_value_usd_m']} | "
                         f"{x['seller']['cash_at_close_usd_m']} ({x['seller']['cash_at_close_pct_of_ask']}%) | "
                         f"{x['buyer']['equity_cheque_usd_m']} | {x['buyer']['irr_pct']}% | {'; '.join(x['why_not'])} |")
            L.append(f"\nRecommended: **{st['recommended']}**. {' '.join(st['notes'])}")
        elif st.get("note"):
            L.append(f"- Structuring: {st['note']}")
        L += [f"- Warnings: {'; '.join(r['warnings'])}" if r["warnings"] else "", ""]
    out = ROOT / "docs" / "proof-run" / "marketplace.md"
    out.write_text("\n".join(L), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(main())
