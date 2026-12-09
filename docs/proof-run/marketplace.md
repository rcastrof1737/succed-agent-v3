# Marketplace demo (v0.3) on HYPOTHETICAL data

Fictitious companies and buyer. All deal terms are illustrative assumptions from `config/marketplace/`.
Buyer mandate: equity budget US$7.0M, KYC verified, control deals only.

## Proyecto Faro Norte (h-01): Seller asks 6.0x seller-adjusted EBITDA (the v0.2 proof-run deal)

- Public card: `{"alias": "Proyecto Faro Norte", "sector": "b2b_services", "country": "US", "revenue_band": "over US$12.5M", "ebitda_margin_band": "10–20%", "transaction_type": "sell_100", "verified": true, "verified_by": "registry"}`
- Access: before approval `public_card`, after a named person approved `approved`
- **Deal Fit 70.0 → negotiate** · components {'mandate': 100.0, 'verification': 80.0, 'price': 60.0, 'structure': 60.0}
- Value range US$11.95M–16.8M (mid 14.29M, 4.94x); ask within range, above midpoint, price fit 60.0

| Structure | Closes? | Seller headline | Seller cash at close | Buyer equity | Buyer IRR | Why not |
|---|---|---|---|---|---|---|
| C. + earn-out | yes | 16.8 | 10.75 (64.0%) | 6.273 | 21.2% |  |
| D. + seller rollover | yes | 16.8 | 9.81 (58.4%) | 5.332 | 21.2% |  |
| A. Bank debt + equity | no | 16.8 | 16.8 (100.0%) | 8.634 | 19.7% | Equity cheque US$8.63M exceeds the buyer's budget US$7.00M; Buyer IRR 19.7% < minimum 20% |
| B. + seller note | no | 16.8 | 13.44 (80.0%) | 10.306 | 16.9% | Equity cheque US$10.31M exceeds the buyer's budget US$7.00M; Buyer IRR 16.9% < minimum 20% |

Recommended: **C. + earn-out**. Buyer bid ceiling at 25% IRR: US$11.56M (4.0x); US$3.36M of the ask moved to an earn-out in candidates C and D
- Warnings: Closes only with an earn-out (3.36M): the seller must accept contingent value

## Proyecto Brisa (h-02): Fair ask, tax-authority verified financials

- Public card: `{"alias": "Proyecto Brisa", "sector": "testing_inspection", "country": "ES", "revenue_band": "over US$12.5M", "ebitda_margin_band": "10–20%", "transaction_type": "sell_100", "verified": true, "verified_by": "tax_authority"}`
- Access: before approval `public_card`, after a named person approved `approved`
- **Deal Fit 85.1 → pursue** · components {'mandate': 100.0, 'verification': 100.0, 'price': 97.4, 'structure': 60.0}
- Value range US$11.25M–15.48M (mid 13.36M, 4.77x); ask within range, above midpoint, price fit 97.4

| Structure | Closes? | Seller headline | Seller cash at close | Buyer equity | Buyer IRR | Why not |
|---|---|---|---|---|---|---|
| A. Bank debt + equity | yes | 13.5 | 13.5 (100.0%) | 6.205 | 23.8% |  |
| B. + seller note | yes | 13.5 | 10.8 (80.0%) | 6.301 | 23.4% |  |
| C. + earn-out | yes | 13.5 | 10.08 (74.7%) | 5.191 | 26.6% |  |
| D. + seller rollover | yes | 13.5 | 9.3 (68.9%) | 4.413 | 26.6% |  |

Recommended: **A. Bank debt + equity**. Buyer bid ceiling at 25% IRR: US$12.60M (4.5x); US$0.90M of the ask moved to an earn-out in candidates C and D


## Proyecto Vela (h-13): Owner wants to sell only 40%: not a control deal

- Public card: `{"alias": "Proyecto Vela", "sector": "testing_inspection", "country": "US", "revenue_band": "over US$12.5M", "ebitda_margin_band": "10–20%", "transaction_type": "sell_stake", "verified": false, "verified_by": "management"}`
- Access: before approval `public_card`, after a named person approved `approved`
- **Deal Fit 40.0 → no_deal** · components {'mandate': 0.0, 'verification': 50.0, 'price': 100.0, 'structure': 0.0}
- Knock-outs: Minority stake for sale: a search fund needs control (51%+); No structure closes at the ask within the buyer's budget, coverage and IRR floor
- Value range US$11.58M–16.23M (mid 13.85M, 4.95x); ask within range, at or below midpoint, price fit 100.0
- Structuring: Seller offers a minority stake: a search fund needs control (51%+). Not modelled.

