# Kit del comprador: las 42 skills dentro de Succed

Generado por `scripts/install_buyer_skills.py` desde `config/buyer_kit/skills_map.yaml`.

Cada skill conserva su texto original. Succed añade quién la usa, qué herramienta del motor hace las cuentas y qué conector trae los datos.

## Capa 0: Tesis y comprador

| Skill | Agente | Herramientas del motor | Conectores |
|---|---|---|---|
| `criterio-de-compra` | `searcher-evaluator` | `save_thesis`, `size_thesis`, `purchase_capacity` | — |
| `ranking-de-sectores` | `searcher-evaluator` | `sector_ranking` | web_research, official_statistics |
| `radiografia-de-sector` | `searcher-evaluator` | `benchmark_multiple` | web_research, official_statistics |
| `capacidad-de-compra` | `searcher-evaluator` | `purchase_capacity`, `debt_capacity` | — |
| `carta-de-presentacion` | `searcher-evaluator` | `create_draft` | email_drafts |

## Capa 1: Originación

| Skill | Agente | Herramientas del motor | Conectores |
|---|---|---|---|
| `mapa-de-zona` | `origination-agent` | `import_companies`, `screen_company` | company_data, spreadsheets |
| `senales-de-relevo` | `origination-agent` | `succession_signals` | company_registry, web_research |
| `lista-de-objetivos` | `origination-agent` | `rank_targets`, `rank_outreach` | web_research |
| `red-de-asesores` | `origination-agent` | `create_draft` | email_drafts, crm |
| `lector-de-anuncios` | `origination-agent` | `quick_screen`, `upsert_company` | web_research |

## Capa 1b: Contacto con el dueño

| Skill | Agente | Herramientas del motor | Conectores |
|---|---|---|---|
| `carta-al-dueno` | `outreach-writer` | `validate_copy`, `queue_sequence` | email_drafts |
| `guion-primera-llamada` | `outreach-writer` | `advance_pipeline` | calendar |
| `seguimiento-de-contactos` | `outreach-writer` | `followups`, `advance_pipeline` | email_drafts, crm, calendar |
| `acta-de-reunion` | `outreach-writer` | `advance_pipeline` | meeting_notes, calendar, email_drafts |

## Capa 2: Criba y lectura de cifras

| Skill | Agente | Herramientas del motor | Conectores |
|---|---|---|---|
| `criba-de-oportunidades` | `screening-agent` | `quick_screen`, `screen_company` | — |
| `lector-de-cuentas` | `screening-agent` | `upsert_company`, `score_company` | data_room, company_registry |
| `lector-de-cuaderno-de-venta` | `screening-agent` | `upsert_company`, `score_company`, `economic_ebitda` | data_room |
| `ebitda-normalizado` | `screening-agent` | `economic_ebitda` | data_room |
| `de-ebitda-a-caja` | `screening-agent` | `cash_bridge` | data_room |
| `circulante` | `screening-agent` | `working_capital` | data_room |
| `deuda-neta` | `screening-agent` | `net_debt` | data_room |
| `concentracion-de-clientes` | `screening-agent` | `customer_concentration` | data_room |
| `dependencia-del-dueno` | `screening-agent` | `owner_dependence`, `economic_ebitda` | — |
| `comparador-de-empresas` | `screening-agent` | `compare_companies`, `deal_fit` | — |

## Capa 3: Valoración, deuda y estructura

| Skill | Agente | Herramientas del motor | Conectores |
|---|---|---|---|
| `valoracion-por-multiplos` | `diligence-agent` | `value_company`, `benchmark_multiple`, `net_debt` | web_research |
| `cobertura-de-deuda` | `diligence-agent` | `debt_coverage`, `debt_capacity` | — |
| `prueba-de-estres` | `diligence-agent` | `stress_test` | — |
| `estructura-de-pago` | `matching-agent` | `structure_deal`, `deal_returns` | — |
| `participaciones-o-activos` | `diligence-agent` | — | legal_research |
| `dossier-para-el-banco` | `syndicate-agent` | `debt_coverage`, `stress_test`, `create_draft` | email_drafts, documents |
| `plan-de-negociacion` | `matching-agent` | `deal_returns`, `structure_deal`, `value_company` | — |
| `preguntas-al-dueno` | `diligence-agent` | `diligence_checklist` | — |

## Capa 4: Revisión a fondo y cierre

| Skill | Agente | Herramientas del motor | Conectores |
|---|---|---|---|
| `lista-de-due-diligence` | `diligence-agent` | `diligence_checklist` | data_room, spreadsheets |
| `revision-fiscal` | `diligence-agent` | `diligence_checklist`, `risk_register` | data_room, legal_research |
| `revision-laboral` | `diligence-agent` | `diligence_checklist`, `risk_register` | data_room, legal_research |
| `revisor-de-contratos` | `diligence-agent` | `diligence_checklist`, `risk_register` | data_room, legal_research |
| `registro-de-riesgos` | `diligence-agent` | `risk_register` | — |
| `carta-de-intenciones` | `diligence-agent` | `draft_loi`, `structure_deal` | legal_research |
| `contrato-de-compraventa` | `diligence-agent` | `risk_register` | data_room, legal_research |
| `lista-de-cierre` | `diligence-agent` | `advance_pipeline` | spreadsheets, calendar |

## Capa 6: Después de comprar

| Skill | Agente | Herramientas del motor | Conectores |
|---|---|---|---|
| `plan-de-100-dias` | `post-close-agent` | `risk_register`, `record_outcome` | calendar, documents |
| `traspaso-del-dueno` | `post-close-agent` | `owner_dependence` | calendar, documents |
