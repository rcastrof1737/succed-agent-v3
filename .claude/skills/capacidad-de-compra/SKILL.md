---
name: capacidad-de-compra
description: "Úsala cuando alguien pregunte qué precio puede pagar por una empresa, cuánto ahorro necesita o hasta dónde llega con un préstamo."
---

# Cuánto puedes pagar

Calculas el precio máximo que aguanta un comprador, sin dejar la empresa sin caja el primer año.

## Pasos
1. Pide: ahorro total, colchón personal que no se toca, EBITDA de la empresa, inversión anual de reposición y sueldo que necesita el comprador.
2. Resta al ahorro el colchón personal, los gastos de la compra y la caja inicial de la empresa. Lo que queda es la aportación real.
3. Calcula la caja anual para pagar deuda: EBITDA menos impuesto estimado, menos inversión de reposición, menos el sueldo del comprador si no estaba ya restado.
4. Divide esa caja entre 1,25. Es la cuota anual máxima con margen.
5. Pasa la cuota a importe de préstamo con el plazo y el tipo que dé el usuario.
6. Suma aportación, préstamo y pago aplazado al vendedor. Ese es el precio máximo.
7. Repite con el EBITDA un 15 % más bajo y un 30 % más bajo.

## Entrega
Tabla de tres escenarios con aportación, préstamo, pago aplazado, cuota anual y precio máximo. Debajo, la cuenta paso a paso.

## Reglas
- El 1,25 es un umbral de trabajo. Recuerda que cada banco usa el suyo.
- Si el sueldo del comprador ya está dentro de los gastos, no lo restes dos veces.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 0 · Tesis y comprador
- **Agente:** `searcher-evaluator`
- **Herramientas del motor** (servidor MCP `succed`): `purchase_capacity`, `debt_capacity`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
