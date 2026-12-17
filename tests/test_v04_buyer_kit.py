"""v0.4 contracts: the 42 "skills-para-comprar" inside Succed.

Each engine test quotes the skill rule it enforces. Wiring tests check that every skill is installed with its
original text, mapped to an agent that exists and to engine tools that exist."""
import asyncio
import re
from pathlib import Path

import yaml

from succed import connectors, mcp_server
from succed.buyer_kit import assessment as a, finance as f, process as p

ROOT = Path(__file__).resolve().parent.parent
SM = yaml.safe_load((ROOT / "config/buyer_kit/skills_map.yaml").read_text(encoding="utf-8"))


# ------------------------------------------------------------------ wiring
def test_every_skill_installed_mapped_and_wired():
    tools = {t.name for t in asyncio.run(mcp_server.mcp.list_tools())}
    agents = {p.stem for p in (ROOT / ".claude/agents").glob("*.md")}
    assert len(SM["skills"]) == 42
    for name, m in SM["skills"].items():
        skill = (ROOT / ".claude/skills" / name / "SKILL.md").read_text(encoding="utf-8")
        assert skill.startswith("---\nname: " + name), name
        assert "<!-- succed:start -->" in skill and "## En Succed" in skill
        assert m["agent"] in agents, (name, m["agent"])
        for t in m["tools"]:
            assert t in tools, (name, t)
        agent_md = (ROOT / ".claude/agents" / f"{m['agent']}.md").read_text(encoding="utf-8")
        assert f"`{name}`" in agent_md
        assert all(f"mcp__succed__{t}" in agent_md for t in m["tools"])


def test_connectors_for_gives_guardrail_and_country_note():
    r = connectors.for_skill("revision-fiscal", "MX")
    assert r["agent"] == "diligence-agent" and "risk_register" in r["engine_tools"]
    assert all(c["guardrail"] for c in r["connectors"])
    assert "SAT" in r["country_note"]["local"]
    email = connectors.for_skill("carta-al-dueno")["connectors"][0]
    assert email["capability"] == "email_drafts" and "Solo borradores" in email["guardrail"]
    assert "error" in connectors.for_skill("no-existe")


def test_no_tool_sends_or_approves():
    names = {t.name for t in asyncio.run(mcp_server.mcp.list_tools())}
    assert not {n for n in names if re.search(r"send|approve|grant", n)}


# ------------------------------------------------------------------ capacidad-de-compra
BASE = dict(savings=600_000, personal_buffer=100_000, deal_costs=60_000, opening_cash=40_000, ebitda=500_000,
            maintenance_capex=50_000, buyer_salary=80_000, tax_rate=0.25, loan_rate=0.055, loan_years=7)


def test_capacity_three_scenarios_and_never_guesses():
    r = f.purchase_capacity(**BASE)
    assert [s["scenario"] for s in r["scenarios"]] == ["EBITDA base", "EBITDA -15%", "EBITDA -30%"]
    assert r["scenarios"][0]["max_price"] > r["scenarios"][1]["max_price"] > r["scenarios"][2]["max_price"]
    assert r["scenarios"][0]["cash_for_debt"] == 277_500           # 500 - 92.5 tax - 50 capex - 80 salary
    miss = f.purchase_capacity(**{**BASE, "personal_buffer": None})
    assert "personal_buffer" in miss["missing"]                      # "Si falta un dato, pídelo"


def test_capacity_salary_not_deducted_twice():
    a1 = f.purchase_capacity(**BASE)["scenarios"][0]["cash_for_debt"]
    a2 = f.purchase_capacity(**{**BASE, "salary_already_in_costs": True, "buyer_salary": None})["scenarios"][0]["cash_for_debt"]
    assert a2 > a1


# ------------------------------------------------------------------ cobertura-de-deuda
def test_coverage_colours_weakest_year_and_max_debt():
    loans = [{"name": "banco", "principal": 1_500_000, "rate": 0.055, "years": 7, "grace_years": 1, "kind": "banco"},
             {"name": "vendedor", "principal": 300_000, "rate": 0.0, "years": 3, "kind": "vendedor"}]
    r = f.debt_coverage(loans, [300_000] * 7)
    assert r["weakest_year"]["colour"] == "rojo"
    ok = f.debt_coverage([dict(loans[0], principal=r["max_bank_debt_all_green"]), loans[1]], [300_000] * 7)
    assert all(y["colour"] == "verde" for y in ok["years"])
    assert "asistencia financiera" in r["legal_note"]


# ------------------------------------------------------------------ circulante / deuda-neta
def test_working_capital_needs_12_months():
    assert "error" in f.working_capital([{"month": "2026-01", "receivables": 1, "inventory": 1, "payables": 1,
                                          "other_operating_liabilities": 0}] * 6)
    months = [{"month": f"2025-{i:02d}", "receivables": 100 + i, "inventory": 50, "payables": 60,
               "other_operating_liabilities": 10, "sales_incl_vat": 120} for i in range(1, 13)]
    r = f.working_capital(months)
    assert r["normal_level_12m_avg"] == round(sum(80 + i for i in range(1, 13)) / 12, 2)
    assert r["last_vs_normal"] > 0 and r["months"][0]["dso"] == round(101 / 120 * 30, 1)


def test_net_debt_never_counts_twice_and_lists_forgotten_items():
    items = [{"name": "prestamo", "amount": 400, "classification": "deuda"},
             {"name": "pagas_devengadas", "amount": 30, "classification": "se_discute"},
             {"name": "proveedores_vencidos", "amount": 50, "classification": "circulante"}]
    r = f.net_debt(items, total_cash=200, operating_cash_needed=80, balance_date="2026-11-30", enterprise_value=2_000)
    assert r["net_debt_buyer_view"] == 400 + 30 - 120 and r["net_debt_seller_view"] == 280
    assert "vacaciones" in r["not_reviewed"] and "pagas_devengadas" not in r["not_reviewed"]
    assert "error" in f.net_debt(items + [items[0]], total_cash=1, operating_cash_needed=0, balance_date="x")


# ------------------------------------------------------------------ prueba-de-estres
def test_stress_starts_from_worst_and_finds_break_point():
    r = f.stress_test(monthly_sales=250_000, gross_margin_pct=38, fixed_costs=60_000, dso_days=45, opening_cash=150_000,
                      debt_service=25_000, maintenance_capex=4_000, top_customer_pct=22, unplanned_capex=80_000)
    assert r["break_point_sales_drop_pct"] == 6.3 and r["base_covers_debt"]
    bad = f.stress_test(monthly_sales=100, gross_margin_pct=30, fixed_costs=25, dso_days=30, opening_cash=10, debt_service=10)
    assert bad["base_covers_debt"] is False and bad["break_point_sales_drop_pct"] is None
    assert r["shocks"][r["worst_shock"]]["min_cash"] == min(v["min_cash"] for k, v in r["shocks"].items() if k != "base")
    assert any("tipo_mas_2pp" in s for s in r["skipped"])              # no floating debt -> shock skipped, not invented


# ------------------------------------------------------------------ criba / concentracion / dependencia / relevo
def test_quick_screen_stops_at_first_no():
    r = a.quick_screen(meets_mandatory_criteria=True, ebitda_last_years=[1, 2, 3], changes_explained=True,
                       top_customer_pct=35, runs_a_month_without_owner=True, asking_price=1, purchase_capacity=2,
                       sale_reason_verifiable=True)
    assert r["stopped_at"] == "dependencia" and len(r["filters"]) == 3    # precio and motivo never evaluated


def test_concentration_merges_groups():
    sales = {"2025": {"A1": 30, "A2": 20, "B": 50, "C": 100}}
    r = a.customer_concentration(sales, groups={"A1": "Grupo A", "A2": "Grupo A"}, gross_margin_pct=40, ebitda=40)
    assert r["by_year"][0]["top1_pct"] == 50.0 and r["scenario_lose_top1"]["ebitda_loss"] == 40.0


def test_owner_dependence_bands_and_licence_alert():
    tasks = {t: {"score": 3} for t in ["vender", "poner_precios", "comprar", "cobrar", "pagar", "contratar",
                                       "producir", "resolver_averias", "hablar_con_el_banco", "clientes_grandes",
                                       "licencias", "avales"]}
    r = a.owner_dependence(tasks, licenses_in_owner_name=["acreditación ENAC"])
    assert r["score"] == 36 and r["band"] == "alta" and "ENAC" in r["top_alert"]
    del tasks["avales"]
    assert a.owner_dependence(tasks)["band"] is None


def test_succession_refuses_personal_data_and_needs_four_signals():
    assert "error" in a.succession_signals({"edad": True})
    few = a.succession_signals({"administrador_mas_25_anos": True, "web_sin_cambios": True})
    assert few["probability"] == "no se sabe"


# ------------------------------------------------------------------ comparador / sectores / objetivos
def test_compare_has_no_total_and_no_tie_on_missing():
    r = a.compare_companies([{"name": "X", "precio": 10, "year": 2025}, {"name": "Y", "precio": None, "year": 2024}])
    row = next(x for x in r["table"] if x["field"] == "precio")
    assert row["values"]["Y"] == "sin dato" and row["best"] is None
    assert "total" not in r and any("Años distintos" in w for w in r["warnings"])


def test_sector_ranking_excludes_three_missing_and_labels_opinion():
    full = {c: {"score": 4, "source": "INE 2025"} for c in ["ingresos_recurrentes", "empresas_pequenas",
            "duenos_cerca_jubilacion", "inversion_necesaria", "dependencia_del_dueno", "licencias",
            "riesgo_tecnologico", "encaje_comprador"]}
    thin = {k: v for k, v in list(full.items())[:5]}
    opin = {**full, "licencias": {"score": 3}}
    r = a.sector_ranking([{"name": "A", "scores": full}, {"name": "B", "scores": thin},
                          {"name": "C", "scores": opin, "buyer_familiarity": 5}])
    assert [x["name"] for x in r["excluded"]] == ["B"]
    c = next(x for x in r["ranking"] if x["name"] == "C")
    assert next(k for k in c["criteria"] if k["criterion"] == "licencias")["label"] == "opinión"


def test_targets_weekly_batches_and_sin_dato():
    rows = [{"name": f"E{i}", "encaje": 1, "relevo": i / 60, "acceso": 1, "cercania": 1} for i in range(60)]
    r = a.rank_targets(rows)
    assert len(r["targets"]) == 50 and r["targets"][0]["week"] == 1 and r["targets"][-1]["week"] == 5
    assert r["targets"][0]["dato_propio"] == "sin dato"


# ------------------------------------------------------------------ registro-de-riesgos / seguimiento
def test_risk_register_recurring_vs_one_off_max_five_and_stop():
    fs = [{"title": "Horas extra sin pagar", "probability": 4, "impact": 3, "outcome": "bajar_precio",
           "recurring": True, "annual_amount": 20},
          {"title": "Multa pendiente", "probability": 5, "impact": 2, "outcome": "retener_dinero", "one_off_amount": 50},
          {"title": "Licencia caducada", "probability": 2, "impact": 5, "outcome": "parar"}]
    fs += [{"title": f"Menor {i}", "probability": 1, "impact": 1, "outcome": "garantia_vendedor"} for i in range(5)]
    r = p.risk_register(fs, price=1_000, entry_multiple=5)
    assert r["price_cut"] == 100 and r["escrow"] == 50 and r["revised_price"] == 900
    assert len(r["renegotiate_top"]) == 5 and r["recommendation"].startswith("PARAR")


def test_followups_cadence_rest_and_do_not_contact():
    cs = [{"company": "A", "status": "sin_contestar", "last_date": "2026-12-01", "first_contact_date": "2026-12-01", "unanswered": 1},
          {"company": "B", "status": "sin_contestar", "last_date": "2026-12-01", "unanswered": 3},
          {"company": "C", "status": "abierto", "last_date": "2026-12-14"},
          {"company": "D", "status": "reunion", "last_date": "2026-12-15", "do_not_contact": True}]
    r = p.followups(cs, "2026-12-16")
    assert [d["company"] for d in r["due_today"]] == ["A"]
    assert r["resting"][0]["company"] == "B" and r["closed_never_contact"] == ["D"]


# ------------------------------------------------------------------ seller door (relevofamiliar.com REA)
from succed import seller_side as sd  # noqa: E402
from succed.models import Thesis  # noqa: E402


def test_sellability_score_weak_point_and_derivation():
    r = sd.sellability_diagnostic({"cuentas": "ambar", "pacto_de_socios": "rojo", "segunda_linea": "verde",
                                   "informe_mensual": "rojo"}, owner_dependence_band="alta", top_customer_pct=12)
    lights = {a["area"]: a["light"] for a in r["areas"]}
    assert lights["dependencia_del_dueno"] == "rojo" and lights["clientes"] == "verde"
    assert r["score_1_to_10"] == round(5 / 12 * 10, 1)        # 0+1+0+2+0+2 and r["main_weak_point"] == "dependencia_del_dueno"
    assert "score_1_to_10" not in sd.sellability_diagnostic({"cuentas": "verde"})


def test_value_levers_ranked_by_impact_per_effort_not_summed():
    r = sd.value_levers(ebitda=1_000, multiple=5, levers=[
        {"name": "director comercial", "ebitda_delta": 0, "multiple_delta": 0.5, "effort": 4},
        {"name": "subir precios 3%", "ebitda_delta": 100, "effort": 2},
        {"name": "informe mensual", "multiple_delta": 0.1, "effort": 1}])
    assert [x["name"] for x in r["levers"]] == ["subir precios 3%", "director comercial", "informe mensual"]
    assert r["levers"][0]["value_impact"] == 500 and "total" not in r


def test_seller_net_proceeds_needs_adviser_rates():
    opts = [{"name": "participaciones", "transaction_costs": 50, "taxable_gain_basis": 100, "tax_rate": 0.23},
            {"name": "activos", "transaction_costs": 60, "taxable_gain_basis": 100, "tax_rate": 0.40, "escrow": 100}]
    r = sd.seller_net_proceeds(enterprise_value=1_600, net_debt=200, options=opts)
    assert r["options"][0]["name"] == "participaciones" and r["options"][1]["cash_at_close"] == r["options"][1]["net_total"] - 100
    assert "errors" in sd.seller_net_proceeds(enterprise_value=1, net_debt=0, options=[{"name": "x"}])


def test_mandate_card_hides_identity_and_demand_counts_real_theses(svc):
    t1 = Thesis(thesis_id="t1", searcher_id="s1", sectors=["hvac"], geographies=["ES"], equity_budget_usd_m=3.0,
                kyc_verified=True, buyer_type="search_fund")
    t2 = Thesis(thesis_id="t2", searcher_id="s2", sectors=["hvac"], geographies=["MX"], buyer_type="family_office")
    for t in (t1, t2):
        svc.store.upsert_thesis(t)
    card = sd.mandate_card(t1)
    assert card["equity_budget_band"] == "US$2.5M–US$5M" and "searcher_id" not in card
    d = sd.buyer_demand(svc.store, "hvac", "ES")
    assert d["buyers"] == 1 and d["by_buyer_type"] == {"search_fund": 1} and d["of_total"] == 2


def test_every_report_linked_from_readme_is_committed():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for link in re.findall(r"\]\((docs/[^)#]+)\)", readme):
        assert (ROOT / link).exists(), f"README links to {link}, which is missing"
