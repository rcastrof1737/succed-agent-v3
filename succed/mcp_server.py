"""MCP server exposing Succed's deterministic engine to Claude Code / Claude Desktop / Agent SDK.

Run:  python -m succed.mcp_server         (stdio; registered in .mcp.json)
The LLM agents read documents and propose structured inputs; these tools score, store and gate them.
No tool here sends anything outside the platform.
"""
from __future__ import annotations

import os
from typing import Any, Optional

try:  # mcp >= 2
    from mcp.server.mcpserver import MCPServer as _Server
except ImportError:  # mcp 1.x
    from mcp.server.fastmcp import FastMCP as _Server  # type: ignore

from .service import Service

INSTRUCTIONS = (
    "Succed scoring engine for search funds. Scores are decision support: always show the breakdown, "
    "confidence and warnings; never present a score as a fact about a person. Outreach, LOIs and memos are "
    "created as drafts that require a named human approval. Never invent financial figures: pass None when unknown."
)

mcp = _Server(name="succed", instructions=INSTRUCTIONS)
_svc: Optional[Service] = None


def svc() -> Service:
    global _svc
    if _svc is None:
        _svc = Service(os.environ.get("SUCCED_DB") or None)
    return _svc


# ----------------------------------------------------------------- searcher selection
@mcp.tool()
def score_searcher(assessment: dict[str, Any], investor_id: str = "", funded_on: Optional[str] = None) -> dict:
    """Aggregate an evidence-backed SearcherAssessment into the 0–100 Searcher Score.
    assessment = {searcher_id, name, ratings: {dimension: {rating 0-5, evidence: [{text, source}]}},
    facts: {etas_training, has_partner, full_time, personal_runway_months, addressable_universe, strengths, geographies},
    syndicate_capacity_usd_m}. Dimensions: operator_capability, search_readiness, thesis_quality, thesis_founder_fit,
    coachability_judgment, network_origination, commitment_structure. Protected attributes are rejected."""
    return svc().score_searcher(assessment, investor_id, funded_on)


@mcp.tool()
def record_partner_decision(subject_id: str, kind: str, decision: str, by_whom: str, reason: str) -> dict:
    """Log a partner decision/override (approve, decline, coach, fund) with a written reason, next to the model score."""
    return svc().record_partner_decision(subject_id, kind, decision, by_whom, reason)


@mcp.tool()
def save_thesis(thesis: dict[str, Any]) -> dict:
    """Save a structured thesis {thesis_id, searcher_id, sectors, geographies, ev_usd_m:[lo,hi], ebitda_usd_m:[lo,hi],
    min_recurring_pct, business_models, keywords, text}."""
    return svc().save_thesis(thesis)


@mcp.tool()
def size_thesis(thesis: dict[str, Any], scale_factor: float = 1.0) -> dict:
    """Thesis Builder: count companies in the dataset matching the thesis; warns if universe < 300 or > 20,000."""
    return svc().size_thesis(thesis, scale_factor)


# ----------------------------------------------------------------- origination & screening
@mcp.tool()
def import_companies(path: str) -> dict:
    """Import companies from a CSV/JSON file (partner feeds, broker exports, registry pulls)."""
    return svc().import_companies(path)


@mcp.tool()
def upsert_company(company: dict[str, Any]) -> dict:
    """Create/update a CompanyProfile extracted by the screening agent. Use code-name `alias`, never the legal name.
    Unknown numbers must be omitted (null), not guessed. Put page/quote references in `evidence`."""
    return svc().upsert_company(company)


@mcp.tool()
def score_company(company_id: str) -> dict:
    """Company Score 0–100 with confidence interval, knock-outs and per-dimension breakdown."""
    return svc().score_company(company_id)


@mcp.tool()
def score_all_companies() -> list:
    """Re-score every company in the store; returns a ranked list."""
    return svc().score_all_companies()


# ----------------------------------------------------------------- matching
@mcp.tool()
def match(searcher_id: str, top_n: int = 10, similarities: Optional[dict[str, float]] = None) -> dict:
    """Fit Index for one searcher against all companies. Gate: Searcher >= 70 AND Company >= 70 (lower bound if
    low confidence). Max 4 searchers per company. `similarities` = optional {company_id: 0..1} semantic scores."""
    return svc().match(searcher_id, top_n, similarities)


# ----------------------------------------------------------------- execution
@mcp.tool()
def create_draft(kind: str, searcher_id: str, company_id: str, body: str) -> dict:
    """Queue an outbound artefact (owner_outreach | loi | ic_memo | investor_update | intro) for HUMAN approval.
    Enforces weekly caps, 21-day owner exclusivity and prohibited claims. Nothing is sent."""
    return svc().draft(kind, searcher_id, company_id, body)


@mcp.tool()
def list_drafts(status: Optional[str] = None) -> list:
    """List drafts (pending_approval | approved | rejected)."""
    return svc().list_drafts(status)


@mcp.tool()
def draft_loi(company_id: str, buyer_entity: str, ev_usd_m: float, cash_at_close_pct: float = 80,
              seller_note_pct: float = 10, rollover_pct: float = 10, exclusivity_days: int = 60,
              transition_months: int = 6, jurisdiction: Optional[str] = None) -> dict:
    """Render a non-binding LOI draft from the jurisdiction template (US, ES, CL, MX, CO)."""
    return svc().loi(company_id, buyer_entity, ev_usd_m, cash_at_close_pct=cash_at_close_pct,
                     seller_note_pct=seller_note_pct, rollover_pct=rollover_pct,
                     exclusivity_days=exclusivity_days, transition_months=transition_months, jurisdiction=jurisdiction)


@mcp.tool()
def draft_ic_memo(searcher_id: str, company_id: str, thesis_summary: str = "", qoe_findings: str = "",
                  risks: str = "", case: Optional[dict[str, Any]] = None) -> dict:
    """Assemble an Investment Committee memo draft from scores, financials and the deal-level returns model."""
    kw: dict[str, Any] = dict(thesis_summary=thesis_summary, qoe_findings=qoe_findings, risks=risks)
    if case:
        kw["case"] = case
    return svc().ic_memo(searcher_id, company_id, **kw)


@mcp.tool()
def advance_pipeline(searcher_id: str, company_id: str, stage: str, on: Optional[str] = None, reason: str = "",
                     entry_ev_ebitda: Optional[float] = None) -> dict:
    """Record a pipeline stage: sourced, contacted, call, nda, ioi, loi, diligence, closed, lost (lost needs a reason)."""
    return svc().advance(searcher_id, company_id, stage, on, reason, entry_ev_ebitda)


# ----------------------------------------------------------------- learning & reporting
@mcp.tool()
def scorecard(as_of: Optional[str] = None, investor_id: Optional[str] = None) -> dict:
    """Weekly investor scorecard: companies scored, % >= 70, funnel, entry multiples, partner agreement, board alerts."""
    return svc().scorecard(as_of, investor_id)


@mcp.tool()
def record_outcome(subject_id: str, kind: str, outcome: bool) -> dict:
    """Record an outcome (e.g. searcher acquired a company; company closed) for the learning loop."""
    return svc().record_outcome(subject_id, kind, outcome)


@mcp.tool()
def calibrate(kind: str = "searcher") -> dict:
    """Suggest re-weighted scores from recorded outcomes (needs >= 30). Suggestion only; partners publish new versions."""
    return svc().calibrate(kind)


@mcp.tool()
def returns_levers(base: Optional[dict[str, Any]] = None, target: Optional[dict[str, Any]] = None) -> list:
    """Illustrative investor IRR/MOIC for one median search, isolating each Succed lever (search time, acquisition
    probability, entry multiple, EBITDA growth). Illustrative, not a forecast."""
    return svc().returns_levers(base, target)


# ----------------------------------------------------------------- v0.2: outreach discipline + deal finance
@mcp.tool()
def screen_company(company_id: str) -> dict:
    """Pass/Fail/Flag screen: business fit, not acquired, no institutional capital, owner findable.
    'private_unknown' is never founder-owned; unverified ownership holds the match until checked."""
    return svc().screen_company(company_id)


@mcp.tool()
def add_contacts(contacts: list[dict[str, Any]]) -> dict:
    """Store owner contacts {contact_id, company_id, first_name, last_name, title, email, linkedin_url,
    location_country, source, email_verification (raw verifier verdict), mailing_address}. Never guess emails."""
    return svc().add_contacts(contacts)


@mcp.tool()
def check_contacts(company_ids: Optional[list[str]] = None, strict: bool = False) -> dict:
    """Title / LinkedIn / geography checks, channel routing, and the deterministic deliverability gate
    (undeliverable, unconfirmed or unverified addresses never get email; projected bounce <= 5%)."""
    return svc().check_contacts(company_ids, strict)


@mcp.tool()
def save_voice_profile(searcher_id: str, profile_md: str) -> dict:
    """Store a searcher's voice profile (patterns only, never raw emails or invented identity)."""
    return svc().save_voice_profile(searcher_id, profile_md)


@mcp.tool()
def validate_copy(copy: dict[str, Any], searcher_id: str = "") -> dict:
    """Structural checks on outreach copy: placeholders, length vs voice range, LinkedIn <= 300 chars,
    sign-off not in Email 1, no false 'I emailed you', prohibited claims, machine-sounding filler, opt-out line."""
    return svc().validate_copy(copy, searcher_id)


@mcp.tool()
def queue_sequence(searcher_id: str, contact_id: str, copy: dict[str, Any], letter: bool = False) -> dict:
    """Plan the multi-touch sequence (Email D0, LinkedIn D1, follow-ups D7/D14, optional letter) and queue every
    step as a draft pending HUMAN approval. Requires check_contacts first. Nothing is sent."""
    return svc().queue_sequence(searcher_id, contact_id, copy, letter)


@mcp.tool()
def rank_outreach(company_ids: list[str]) -> dict:
    """Rank companies before an expensive touch (letters). Unknown data = 0.3, never 0. Suggests cutoffs only."""
    return svc().rank_outreach(company_ids)


@mcp.tool()
def economic_ebitda(reported_ebitda: float, add_backs: list[dict[str, Any]],
                    operator_salary_usd_m: Optional[float] = None) -> dict:
    """Reported -> seller-adjusted -> economic EBITDA. Each add-back {label, amount_usd_m, category, decision?,
    evidence}. Suspect categories are rejected by default; unevidenced ones count 50%."""
    return svc().economic_ebitda(reported_ebitda, add_backs, operator_salary_usd_m)


@mcp.tool()
def deal_returns(deal: dict[str, Any], entries: Optional[list[float]] = None, exits: Optional[list[float]] = None) -> dict:
    """Deal-level LBO: sources & uses, yearly deleveraging, attribution, covenant headroom, bear/base/bull,
    entry x exit sensitivity and bid ceiling. deal = {entry_ebitda_usd_m, entry_multiple, ...assumptions}."""
    return svc().deal_returns(deal, entries, exits)


@mcp.tool()
def debt_capacity(ebitda_usd_m: float, operator_salary_usd_m: float, maintenance_capex_usd_m: float,
                  add_backs_usd_m: float = 0.0, deductions_usd_m: float = 0.0, bank_share: float = 0.70,
                  bank_rate: float = 0.105, bank_years: float = 10, seller_note_share: float = 0.10,
                  seller_rate: float = 0.06, seller_years: float = 5, seller_note_full_standby: bool = False,
                  dscr_target: float = 1.25, asking_price_usd_m: Optional[float] = None, country: str = "US",
                  sba_eligibility_confirmed: bool = False) -> dict:
    """Lender view: cash available for debt, supported price, coverage at the ask; SBA 7(a) checks for US deals only."""
    return svc().debt_capacity(ebitda_usd_m=ebitda_usd_m, operator_salary_usd_m=operator_salary_usd_m,
                               maintenance_capex_usd_m=maintenance_capex_usd_m, add_backs_usd_m=add_backs_usd_m,
                               deductions_usd_m=deductions_usd_m, bank_share=bank_share, bank_rate=bank_rate,
                               bank_years=bank_years, seller_note_share=seller_note_share, seller_rate=seller_rate,
                               seller_years=seller_years, seller_note_full_standby=seller_note_full_standby,
                               dscr_target=dscr_target, asking_price_usd_m=asking_price_usd_m, country=country,
                               sba_eligibility_confirmed=sba_eligibility_confirmed)


@mcp.tool()
def benchmark_multiple(sector: str, ev_usd_m: float, entry_multiple: float) -> dict:
    """Place an entry EV/EBITDA against disclosed SMB deal multiples (median, p25-p75, n>=10). Never imputes."""
    return svc().benchmark_multiple(sector, ev_usd_m, entry_multiple)


@mcp.tool()
def diligence_checklist(sector: str) -> list:
    """Search-fund diligence checklist by workstream with P0/P1 priorities and sector add-ons."""
    return svc().diligence_checklist(sector)


@mcp.tool()
def investor_shortlist(path: str, brief: dict[str, Any], top: int = 20) -> dict:
    """Score co-investors (CSV) for a searcher's equity gap: brief = {sector, country, equity_gap_usd_m, typologies}."""
    return svc().investor_shortlist(path, brief, top)


@mcp.tool()
def run_cycle(searcher_id: str, companies_path: Optional[str] = None, contacts_path: Optional[str] = None,
              copy_path: Optional[str] = None, as_of: Optional[str] = None, auto: bool = False,
              letters_for: Optional[list[str]] = None) -> dict:
    """One gated outreach cycle: ingest -> screen -> match -> contacts + deliverability gate -> copy checks ->
    rank -> sequences queued as drafts. auto=True approves spend gates only within budget caps. Always halts
    before sending (G4). Writes runs/cycle-<searcher>-<date>/ with a funnel summary."""
    return svc().run_cycle(searcher_id, companies_path, contacts_path, copy_path, as_of, auto, None, letters_for)


# ---------------------------------------------------------------- v0.3 marketplace fusion
@mcp.tool()
def value_company(economic_ebitda_usd_m: float, sector: str, country: str, ebitda_growth: float = 0.05,
                  fcf_conversion: float = 0.60, maintenance_capex_usd_m: float = 0.0,
                  asking_price_usd_m: Optional[float] = None, net_debt_usd_m: float = 0.0,
                  discount_rate: Optional[float] = None) -> dict:
    """Triangulated value range: comparable multiples (never imputed), DCF and the buyer's view (bid ceiling at a
    target IRR capped by lender-financeable price). Soccer field, concluded EV/equity range and price fit of the ask."""
    return svc().value_company(economic_ebitda_usd_m, sector, country, ebitda_growth=ebitda_growth,
                               fcf_conversion=fcf_conversion, maintenance_capex_usd_m=maintenance_capex_usd_m,
                               asking_price_usd_m=asking_price_usd_m, net_debt_usd_m=net_debt_usd_m,
                               discount_rate=discount_rate)


@mcp.tool()
def structure_deal(asking_price_usd_m: float, economic_ebitda_usd_m: float, country: str,
                   buyer_equity_budget_usd_m: Optional[float] = None, maintenance_capex_usd_m: float = 0.0,
                   ebitda_growth: float = 0.06, fcf_conversion: float = 0.60, transaction_type: str = "sell_100",
                   stake_for_sale_pct: Optional[float] = None) -> dict:
    """Candidate structures (bank debt, seller note on standby, earn-out, rollover) checked for coverage, the buyer's
    equity budget and IRR floor; ranked by seller cash at close then buyer IRR. Terms are illustrative assumptions."""
    return svc().structure_deal(asking_price_usd_m, economic_ebitda_usd_m, country,
                                buyer_equity_budget_usd_m=buyer_equity_budget_usd_m,
                                maintenance_capex_usd_m=maintenance_capex_usd_m, ebitda_growth=ebitda_growth,
                                fcf_conversion=fcf_conversion, transaction_type=transaction_type,
                                stake_for_sale_pct=stake_for_sale_pct)


@mcp.tool()
def deal_fit(searcher_id: str, company_id: str, economic_ebitda_usd_m: Optional[float] = None) -> dict:
    """Deal Fit for one searcher and one company: price, structure, mandate and verification, with knock-outs."""
    return svc().deal_fit(searcher_id, company_id, economic_ebitda_usd_m)


@mcp.tool()
def rank_deals(searcher_id: str, top_n: int = 10) -> dict:
    """Fit Index gate first, then Deal Fit for every proposed introduction: pursue / negotiate / pass / no_deal."""
    return svc().rank_deals(searcher_id, top_n)


@mcp.tool()
def public_card(company_id: str) -> dict:
    """What any buyer may see before access: alias, sector, country, revenue band, margin band, verified badge."""
    return svc().public_card(company_id)


@mcp.tool()
def request_access(searcher_id: str, company_id: str, nda_accepted: bool) -> dict:
    """Record the buyer's NDA acceptance and request access. A named person on the seller side approves each buyer
    (CLI: succed grant-access). Agents cannot approve; max 4 buyers hold access per company."""
    return svc().request_access(searcher_id, company_id, nda_accepted)


@mcp.tool()
def company_for(searcher_id: str, company_id: str) -> dict:
    """Full profile if this searcher's access was approved, otherwise only the public card."""
    return svc().company_for(searcher_id, company_id)


# ---------------------------------------------------------------- v0.4 buyer kit (skills-para-comprar)
from . import connectors as _conn  # noqa: E402
from .buyer_kit import assessment as _bk_a, finance as _bk_f, process as _bk_p  # noqa: E402


@mcp.tool()
def purchase_capacity(savings: Optional[float], personal_buffer: Optional[float], deal_costs: Optional[float],
                      opening_cash: Optional[float], ebitda: Optional[float], maintenance_capex: Optional[float],
                      buyer_salary: Optional[float], loan_rate: Optional[float], loan_years: Optional[float],
                      estimated_tax: Optional[float] = None, tax_rate: Optional[float] = None,
                      salary_already_in_costs: bool = False, seller_deferred: float = 0.0,
                      seller_deferred_years: Optional[float] = None, dscr: Optional[float] = None) -> dict:
    """capacidad-de-compra: maximum price a buyer can pay at EBITDA base, -15% and -30%. Missing inputs are returned, never guessed."""
    return _bk_f.purchase_capacity(**{k: v for k, v in locals().items()})


@mcp.tool()
def cash_bridge(years: list[dict]) -> dict:
    """de-ebitda-a-caja: normalized EBITDA to cash for debt per year (maintenance capex, working capital, tax, other payments)."""
    return _bk_f.cash_bridge(years)


@mcp.tool()
def working_capital(months: list[dict], growth: Optional[float] = None) -> dict:
    """circulante: monthly working capital, days, 12-month normal level, last-month adjustment, cash needed to grow. Needs 12+ months."""
    return _bk_f.working_capital(months, growth)


@mcp.tool()
def net_debt(items: list[dict], total_cash: Optional[float], operating_cash_needed: Optional[float],
             balance_date: Optional[str], restricted_cash: float = 0.0, enterprise_value: Optional[float] = None) -> dict:
    """deuda-neta: net debt and EV-to-equity bridge; each item is deuda, se_discute or circulante (never two). Lists the 12 often-forgotten items not reviewed."""
    return _bk_f.net_debt(items, total_cash=total_cash, restricted_cash=restricted_cash,
                          operating_cash_needed=operating_cash_needed, enterprise_value=enterprise_value,
                          balance_date=balance_date)


@mcp.tool()
def debt_coverage(loans: list[dict], cash_for_debt: list[float]) -> dict:
    """cobertura-de-deuda: yearly schedule of all debt (bank, seller, existing), coverage with green/amber/red, weakest year, max bank debt, three levers."""
    return _bk_f.debt_coverage(loans, cash_for_debt)


@mcp.tool()
def stress_test(monthly_sales: Optional[float], gross_margin_pct: Optional[float], fixed_costs: Optional[float],
                dso_days: Optional[float], opening_cash: Optional[float], debt_service: Optional[float],
                maintenance_capex: float = 0.0, top_customer_pct: Optional[float] = None, floating_debt: float = 0.0,
                unplanned_capex: Optional[float] = None, combined: Optional[list[str]] = None) -> dict:
    """prueba-de-estres: 24-month cash under six shocks, two combined, and the sales drop that breaks debt service."""
    return _bk_f.stress_test(monthly_sales=monthly_sales, gross_margin_pct=gross_margin_pct, fixed_costs=fixed_costs,
                             dso_days=dso_days, opening_cash=opening_cash, debt_service=debt_service,
                             maintenance_capex=maintenance_capex, top_customer_pct=top_customer_pct,
                             floating_debt=floating_debt, unplanned_capex=unplanned_capex, combined=combined)


@mcp.tool()
def quick_screen(meets_mandatory_criteria: Optional[bool], ebitda_last_years: Optional[list[float]],
                 changes_explained: Optional[bool], top_customer_pct: Optional[float],
                 runs_a_month_without_owner: Optional[bool], asking_price: Optional[float],
                 purchase_capacity: Optional[float], sale_reason_verifiable: Optional[bool],
                 evidence: Optional[dict] = None) -> dict:
    """criba-de-oportunidades: five filters in order (fit, profit, dependence, price, reason); stops at the first 'no'."""
    return _bk_a.quick_screen(**{k: v for k, v in locals().items()})


@mcp.tool()
def customer_concentration(sales_by_year: dict, groups: Optional[dict] = None, gross_margin_pct: Optional[float] = None,
                           avoidable_costs: Optional[dict] = None, ebitda: Optional[float] = None) -> dict:
    """concentracion-de-clientes: top 1/5/10 shares, retention, EBITDA if the top customer leaves or the top 3 lose half."""
    return _bk_a.customer_concentration(sales_by_year, groups=groups, gross_margin_pct=gross_margin_pct,
                                        avoidable_costs=avoidable_costs, ebitda=ebitda)


@mcp.tool()
def owner_dependence(tasks: dict, replacement_hires: Optional[list[dict]] = None,
                     licenses_in_owner_name: Optional[list[str]] = None) -> dict:
    """dependencia-del-dueno: 12 tasks scored 0-3 (out of 36), band, cost of replacing the owner, licences in the owner's name."""
    return _bk_a.owner_dependence(tasks, replacement_hires=replacement_hires,
                                  licenses_in_owner_name=licenses_in_owner_name)


@mcp.tool()
def succession_signals(signals: dict, sources: Optional[dict] = None) -> dict:
    """senales-de-relevo: eight public company signals; under four checked the answer is 'no se sabe'. Personal data is refused."""
    return _bk_a.succession_signals(signals, sources)


@mcp.tool()
def compare_companies(companies: list[dict]) -> dict:
    """comparador-de-empresas: 12 fields side by side, best and worst per row, 'sin dato' never a tie, no summed score."""
    return _bk_a.compare_companies(companies)


@mcp.tool()
def sector_ranking(sectors: list[dict]) -> dict:
    """ranking-de-sectores: eight criteria 1-5 (out of 40); unsourced scores labelled 'opinión'; 3+ missing are excluded."""
    return _bk_a.sector_ranking(sectors)


@mcp.tool()
def rank_targets(companies: list[dict]) -> dict:
    """lista-de-objetivos: fit 40, succession 30, access 20, proximity 10; top 50 in five weeks of 10."""
    return _bk_a.rank_targets(companies)


@mcp.tool()
def risk_register(findings: list[dict], price: Optional[float] = None, entry_multiple: Optional[float] = None) -> dict:
    """registro-de-riesgos: probability x impact, one outcome per risk, recurring vs one-off effect on price, max 5 points to renegotiate, stop items."""
    return _bk_p.risk_register(findings, price=price, entry_multiple=entry_multiple)


@mcp.tool()
def followups(contacts: list[dict], today: str) -> dict:
    """seguimiento-de-contactos: who is due today (10/25 days unanswered, 7 days open, next day after a meeting), resting and closed. Sends nothing."""
    return _bk_p.followups(contacts, today)


@mcp.tool()
def connectors_for(skill: str, country: Optional[str] = None) -> dict:
    """Which layer, agent, engine tools, connectors (with guardrails) and country note serve a buyer skill."""
    return _conn.for_skill(skill, country)


# ---------------------------------------------------------------- v0.4 seller door (from relevofamiliar.com REA)
from . import seller_side as _seller  # noqa: E402


@mcp.tool()
def sellability_diagnostic(areas: dict, evidence: Optional[dict] = None, owner_dependence_band: Optional[str] = None,
                           top_customer_pct: Optional[float] = None) -> dict:
    """Six traffic lights (owner dependence, accounts, shareholder agreement, second line, customers, monthly report), a 1-10 score and the main weak point."""
    return _seller.sellability_diagnostic(areas, evidence=evidence, owner_dependence_band=owner_dependence_band,
                                          top_customer_pct=top_customer_pct)


@mcp.tool()
def value_levers(ebitda: Optional[float], multiple: Optional[float], levers: list[dict]) -> dict:
    """Value impact of each improvement (EBITDA or multiple), priced alone and ranked by impact per unit of effort; top 5."""
    return _seller.value_levers(ebitda=ebitda, multiple=multiple, levers=levers)


@mcp.tool()
def seller_net_proceeds(enterprise_value: Optional[float], net_debt: Optional[float], options: list[dict]) -> dict:
    """Compare ways to sell (e.g. shares vs assets) with tax rates and gain basis supplied by the seller's tax adviser."""
    return _seller.seller_net_proceeds(enterprise_value=enterprise_value, net_debt=net_debt, options=options)


@mcp.tool()
def mandate_card(searcher_id: str) -> dict:
    """Banded public card of a buyer's mandate, for an owner deciding whether to approve access. No name."""
    th = svc().store.thesis_for(searcher_id)
    return _seller.mandate_card(th) if th else {"error": "thesis not found"}


@mcp.tool()
def buyer_demand(sector: str, country: Optional[str] = None) -> dict:
    """How many saved buyer theses look at a sector (and country), by buyer type. Real Succed data only."""
    return _seller.buyer_demand(svc().store, sector, country)


@mcp.tool()
def listing_metrics(company_id: str, today: str) -> dict:
    """Traction of one listing: access requests by status and days since the first request."""
    return _seller.listing_metrics(svc().store, company_id, today)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
