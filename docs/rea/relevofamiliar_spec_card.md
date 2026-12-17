# REA spec card: Relevo Familiar (relevofamiliar.com), Spain

Method: the "Dissect" step of the reverse-engineer-anything / ReaFuse workflow, as in `spec_cards.md`.
Public, logged-out pages only, read in a browser on 16 December 2026, optional cookies declined. The four
logged-in portals (buyer, seller, advisor, referrals at plataforma.relevofamiliar.com) were **not** opened, so
where the site uses the 42 buyer skills is not visible from here. Nothing was copied: no code, copy, design,
listings, multiples tables or sector studies. Figures below are the site's own claims, not verified.

| Area | Observed behavior |
|---|---|
| Positioning | "Two doors": owners without a successor and people who want to buy. SMBs with EBITDA from about €300k to €5M; a lighter service for smaller ones. |
| Seller preparation | Owners selling in 2–4 years get a six-area traffic-light diagnosis (owner dependence, accounts, shareholder agreement, second line, customers, monthly report), levers priced in euros and ordered by impact and effort, a 12-month plan and a quarterly re-valuation. |
| Free seller tools | 5-minute value range by sector multiple; 20-minute advanced valuation; 10-question sellability score from 1 to 10 with the main weak point; 60-question version against sector averages; after-tax net proceeds calculator comparing ways to sell; "10 mistakes that kill a sale". |
| Valuation method shown | Adjusted EBITDA × sector multiple, adjusted for size and for risk, minus net debt, then working capital. Sector multiples cite a third-party survey with date and sample. A sector without its own reference gets none ("no inventamos una"). |
| Buyer types | Seven buyer types compared on size, price, payment form, whether the owner stays, timeline and what each asks for; "your EBITDA decides whom to call first". |
| Marketplace | Anonymous listings (code name, region, revenue and EBITDA as approximations, years, % for sale, the owner's reason in a quote). Also public **buyer mandates** (what buyers are looking for), managers looking for a company to run, and niche listings. Filters by region, sector, amount; origin shown (own mandate vs advisor). |
| Demand signals | Each sector page states how many registered buyers look in that sector; case studies show interested buyers per listing and months to sale. |
| Confidentiality | Name withheld until NDA; the owner knows who the buyer is before each meeting; owner decides when staff are told. |
| Buyer services | Search: thesis validated in two weeks, long list ranked by fit and probability of sale, discreet owner calls in months 2–4 (illustrative funnel 250 → 42 → 6). Buy-side: valuation with three methods, financial model, LOI strategy, negotiation, due diligence coordination. Fixed fee credited against the success fee. |
| Channels | Advisors publish their portfolio companies without exclusivity and keep their mandate; referrers earn part of the fee. |
| Education | 9-week cohort course for buyers with practitioner guests; weekly video, article and newsletter on one deal concept. |
| Sector studies | 24 sector studies scored out of 25 (five criteria from 1 to 5), with public sources on every page. |

## What Succed takes (behavior, re-implemented)

1. **Seller door.** A sellability diagnostic and euro-priced value levers, so owners preparing to sell become future, better-prepared deal flow (`sellability_diagnostic`, `value_levers`).
2. **Seller net proceeds.** Compare ways to sell with tax rates the seller's adviser supplies; Succed never hard-codes tax law (`seller_net_proceeds`).
3. **Reverse disclosure.** Banded public cards for buyer mandates, shown to an owner before they approve a buyer (`mandate_card`).
4. **Demand counts from real data.** How many saved buyer theses look at a sector and country, by buyer type and budget (`buyer_demand`).
5. **Listing traction.** Access requests, approvals and days live per listing, from the access log (`listing_metrics`).

Not taken: their multiples table and sector studies (their content), the course, and anything behind login.
