# REA spec cards: Deale and Adquiere (clean room, behavior only)

Method: the "Dissect" step of the Reverse Engineer Anything workflow (github.com/topics/reverse-engineer-anything,
in particular sickpyramid/ReaFuse: Find → Dissect → Fuse → Contract → Grow → Verify → Originality → Report).

Scope and rules we followed
- Only public, logged-out pages, read in a normal browser on 8 December 2026. No login, no scraping behind
  authentication, no bundle unpacking, no security probing of third-party sites (REA's web-bundle-recovery and
  website-audit skills are for systems you own or are authorized to test).
- A spec card records **what the product visibly does**, never its code, copy, design or data. Nothing in
  Succed is copied from either site. Their listings are not imported.
- Claims each site makes about itself (user counts, deals closed) are recorded as *their claims*, not verified.

---

## Donor A: Deale (deale.es), Spain

| Area | Observed behavior |
|---|---|
| Sides | Three roles: company (seller), investor (buyer: industrial, individual, family office, search fund), advisor (sell-side and buy-side mandates). |
| Listing card (public) | Code-name alias, province, sector, one-line description, revenue, EBITDA, adjusted EBITDA, asking-price label with value hidden until login. |
| Browse | Sort and filter by province, revenue, EBITDA, "all filters"; region and province landing pages (SEO). |
| Buyer profile | Shows available capital range and desired stake (e.g. 100%). Identities anonymized as role codes. |
| Deal flow | Sign NDA in platform → send interest → connection request the seller can accept → meeting request. Free investor tier capped at 10 interests. |
| Recommendations | "Weekly recommendations adjusted to your thesis" for investors; dedicated deal manager. |
| Valuation | Free lead-gen valuation from the company's tax ID (NIF) plus contact details, then an intent question ("how interested are you in investors?"). Paid seller plans add a DCF valuation. |
| Proof | Closed-deal case studies with days to close, revenue, EBITDA; "similar companies" links. |
| Pricing | Seller: free, or €500 / €1,000 per month refundable on closing, plus 2.5% success fee. Investor: free (10 interests) or €250/month refundable, plus 1% success fee. Advisor: €250–500/month, 15% of advisor fees. |
| Trust | "Verified companies", public-funding badges (ENISA, CDTI-Neotec, EU), named institutional partners. |
| Claims (theirs) | 25,000 users, 3,000 companies for sale, 12,000 buyers with €2,900M+ available, 200 deals, 120 average days to close. Case studies on the same page range 76–702 days. |

**What Deale does best:** liquidity and two-sided profiles (buyer capital and stake are first-class data), a
refundable-subscription-plus-success-fee model that aligns incentives, and registry-ID valuation that turns a tax ID into
a lead with almost no seller effort.

**What it lacks:** no visible structuring or financing logic, no searcher-specific evaluation, valuation is a lead magnet
rather than a decision tool, exact figures on public cards (more exposure than needed before NDA).

---

## Donor B: Adquiere (adquiere.co), Mexico and LatAm

| Area | Observed behavior |
|---|---|
| Sides | Sellers, buyers/investors (KYC required), advisors bringing mandates. Sell 100%, sell a stake, or raise growth capital. |
| Listing card (public) | Code (AD-nnn), "Verified" badge, revenue **band** in USD, EBITDA **margin band**, transaction type, company size class, state and country. No exact figures, no price. |
| Browse | Filters: industry, type, EBITDA, interest (transaction type), country, revenue; USD display; 10+ countries. |
| Deal flow | Anonymous listing → buyer requests access → one-click NDA → **seller approves each buyer one by one** → data room → direct 1:1 negotiation; optional M&A team. |
| Verified financials ("Pulso") | Connects to the Mexican tax authority (SAT e-invoices) and builds revenue, customers/suppliers concentration, collections, payroll, anomalies and QoE-style normalization, monthly. |
| Valuation ("Valora") | Three methods (transaction comps, DCF, buyer perspective) weighted by profile, adjusted by country, industry and size; soccer-field chart; EV and equity range; benchmarks with a verdict per metric. Free range and multiple; full report US$999. Claims 55,000+ private transactions and calibration on 30+ cases. |
| Proof | Closed deals with days to close, NDAs signed, LOIs received, order of magnitude of value (e.g. 105 days, 6 NDAs, 3 LOIs). |
| Pricing | Free listing with 2% success fee; US$199/month + 4% for priority, verification and full valuation; custom for full sell-side; add-ons (Pulso US$99/month, CFO-as-a-service US$649/month, verification US$199/year, newsletter spotlight US$99). |
| Disclaimer | Does not channel funds or operate investment vehicles; parties manage agreements. |

**What Adquiere does best:** verified financials from tax-authority data, a defensible triangulated valuation, banded
disclosure that protects sellers, seller-controlled access, and transparent funnel metrics (NDAs → LOIs → days).

**What it lacks:** no buyer-side capital or structure logic, no searcher scoring, valuation stops at "what it's worth",
not "what this buyer can pay and how to finance it".

---

## The gap neither fills

Both answer **"what is this company worth?"** Neither answers **"what can this specific searcher pay, and with what
structure (bank debt, seller note, earn-out, rollover) does the deal close at a price the seller accepts and a return
the investors need?"** That is the fusion target for Succed.
