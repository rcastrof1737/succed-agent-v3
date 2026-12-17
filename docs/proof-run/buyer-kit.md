# Kit del comprador en Proyecto Faro (datos HIPOTÉTICOS)

Teaser ficticio (`data/sample/teaser_proyecto_faro.md`) y supuestos inventados para la demo. Millones de euros.

## 1. capacidad-de-compra → `purchase_capacity`

| Escenario | Caja para deuda | Préstamo | Precio máximo |
|---|---|---|---|
| EBITDA base | 1.26 | 3.6 | 8.45 |
| EBITDA -15% | 1.01 | 2.45 | 7.3 |
| EBITDA -30% | 0.75 | 1.3 | 6.15 |

## 2. criba-de-oportunidades → `quick_screen`

**Descartar: falla el filtro 'precio'**. Preguntas: ¿Peso del cliente mayor y aguanta un mes sin el dueño?

## 3. cobertura-de-deuda → `debt_coverage`

Año más débil: 2 (cobertura 0.76, rojo). Deuda bancaria máxima con todos los años en verde: 3.54.
Palancas (cobertura mínima): {'mas_plazo_2_anos': 0.9, 'menos_precio_10pct_deuda_banco': 0.82, 'mas_aplazado_10pct_al_vendedor_con_2_anos_carencia': 0.75}

## 4. prueba-de-estres → `stress_test`

Peor golpe: **combinado:ventas_menos_20+cobro_mas_30_dias** (caja mínima -2.3, mes 24). El caso base ya no paga la cuota: hace falta menos deuda, más plazo o menos precio.

## 5. dependencia-del-dueno → `owner_dependence`

20/36, dependencia **media**.

## 6. registro-de-riesgos → `risk_register`

Rebaja de precio 0.88 → precio revisado 14.12. Puntos para renegociar: Equipo de ensayo antiguo sin reponer, Contrato marco del mayor cliente vence en 2027, Sueldo del dueño por debajo de mercado.

## 7. Puerta del vendedor (de Relevo Familiar) → `sellability_diagnostic`, `value_levers`

Nota de vendibilidad **7.5/10**; punto débil: dependencia_del_dueno.

| Palanca | Impacto en valor | Esfuerzo |
|---|---|---|
| Revisión de precios en contratos antiguos | 0.8 | 2 |
| Renovar contratos marco a 3 años | 0.67 | 2 |
| Director técnico que firme los informes | 0.9 | 3 |

## 8. Conectores → `connectors_for`

`revision-laboral`: agente `diligence-agent`, herramientas ['diligence_checklist', 'risk_register'], conectores ['data_room', 'legal_research']; España: Convenio colectivo, cotizaciones a la Seguridad Social, registro de jornada.
