"""Buyer kit + seller door on Proyecto Faro (fictitious teaser + HYPOTHETICAL inputs).

python scripts/run_buyer_kit_demo.py -> docs/proof-run/buyer-kit.md
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from succed import connectors, seller_side as sd  # noqa: E402
from succed.buyer_kit import assessment as a, finance as f, process as p  # noqa: E402


def main() -> Path:
    d = json.loads((ROOT / "data" / "hypothetical" / "buyer_kit_faro.json").read_text(encoding="utf-8"))
    t, b, e = d["teaser"], d["buyer_hyp"], d["ebitda_normalized_hyp"]
    L = ["# Kit del comprador en Proyecto Faro (datos HIPOTÉTICOS)", "",
         "Teaser ficticio (`data/sample/teaser_proyecto_faro.md`) y supuestos inventados para la demo. Millones de euros.", ""]
    cap = f.purchase_capacity(ebitda=e, maintenance_capex=t["capex"], **b)
    L += ["## 1. capacidad-de-compra → `purchase_capacity`", "", "| Escenario | Caja para deuda | Préstamo | Precio máximo |", "|---|---|---|---|"]
    L += [f"| {s['scenario']} | {s['cash_for_debt']} | {s['loan']} | {s['max_price']} |" for s in cap["scenarios"]]
    qs = a.quick_screen(meets_mandatory_criteria=True, ebitda_last_years=[1.9, 2.1, 2.4], changes_explained=True,
                        top_customer_pct=t["top_customer_pct"], runs_a_month_without_owner=None,
                        asking_price=t["asking_ev"], purchase_capacity=cap["scenarios"][0]["max_price"],
                        sale_reason_verifiable=True)
    L += ["", "## 2. criba-de-oportunidades → `quick_screen`", "", f"**{qs['verdict']}**. Preguntas: {'; '.join(qs['questions']) or 'ninguna'}"]
    cov = f.debt_coverage(d["loans_hyp"], d["cash_for_debt_hyp"])
    w = cov["weakest_year"]
    L += ["", "## 3. cobertura-de-deuda → `debt_coverage`", "",
          f"Año más débil: {w['year']} (cobertura {w['coverage']}, {w['colour']}). Deuda bancaria máxima con todos los años en verde: {cov['max_bank_debt_all_green']}.",
          f"Palancas (cobertura mínima): {cov['levers_min_coverage']}"]
    st = f.stress_test(top_customer_pct=t["top_customer_pct"], **d["monthly_hyp"])
    L += ["", "## 4. prueba-de-estres → `stress_test`", "", f"Peor golpe: **{st['worst_shock']}** "
          f"(caja mínima {st['shocks'][st['worst_shock']]['min_cash']}, mes {st['shocks'][st['worst_shock']]['month_of_min']}). "
          f"{st['headline']}."]
    od = a.owner_dependence({k: {"score": v} for k, v in d["owner_tasks_hyp"].items()})
    L += ["", "## 5. dependencia-del-dueno → `owner_dependence`", "", f"{od['score']}/36, dependencia **{od['band']}**."]
    rr = p.risk_register(d["risks_hyp"], price=t["asking_ev"], entry_multiple=round(t["asking_ev"] / e, 2))
    L += ["", "## 6. registro-de-riesgos → `risk_register`", "",
          f"Rebaja de precio {rr['price_cut']} → precio revisado {rr['revised_price']}. Puntos para renegociar: "
          f"{', '.join(r['title'] for r in rr['renegotiate_top'])}."]
    sell = sd.sellability_diagnostic(d["seller_areas_hyp"], owner_dependence_band=od["band"], top_customer_pct=t["top_customer_pct"])
    lev = sd.value_levers(ebitda=e, multiple=round(t["asking_ev"] / e, 2), levers=d["levers_hyp"])
    L += ["", "## 7. Puerta del vendedor (de Relevo Familiar) → `sellability_diagnostic`, `value_levers`", "",
          f"Nota de vendibilidad **{sell['score_1_to_10']}/10**; punto débil: {sell['main_weak_point']}.", "",
          "| Palanca | Impacto en valor | Esfuerzo |", "|---|---|---|"]
    L += [f"| {x['name']} | {x['value_impact']} | {x['effort']} |" for x in lev["levers"]]
    c = connectors.for_skill("revision-laboral", "ES")
    L += ["", "## 8. Conectores → `connectors_for`", "", f"`revision-laboral`: agente `{c['agent']}`, herramientas {c['engine_tools']}, "
          f"conectores {[x['capability'] for x in c['connectors']]}; España: {c['country_note']['local']}.", ""]
    out = ROOT / "docs" / "proof-run" / "buyer-kit.md"
    out.write_text("\n".join(L), encoding="utf-8")
    return out


if __name__ == "__main__":
    print(main())
