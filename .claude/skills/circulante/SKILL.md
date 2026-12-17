---
name: circulante
description: "Úsala cuando haya que calcular el circulante de una empresa, fijar el nivel normal en una compra o prever falta de caja."
---

# Dinero atrapado en el día a día

Calculas el circulante: el dinero atrapado entre que pagas a proveedores y cobras a clientes.

## Pasos
1. Por cada mes, suma clientes y existencias, y resta proveedores y otras deudas del negocio. Deja fuera caja y préstamos.
2. Calcula los días de cobro sobre ventas con IVA, los de existencias sobre coste y los de pago sobre compras con IVA.
3. Calcula la media de 12 meses, el máximo y el mínimo, con su mes.
4. Compara el último mes con la media. Esa diferencia se negocia en el precio.
5. Busca trampas: proveedores sin pagar, cobros adelantados, existencias que ya no se venden y facturas viejas.
6. Calcula el dinero extra si las ventas crecen un 10 %.

## Entrega
Tabla mensual, nivel normal propuesto, ajuste en euros y caja mínima para el primer día.

## Reglas
- Con un solo balance al año no se puede fijar un nivel normal. Pide los meses.
- En un negocio de temporada, 12 meses es el mínimo y 24 es mejor.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 2 · Criba y lectura de cifras
- **Agente:** `screening-agent`
- **Herramientas del motor** (servidor MCP `succed`): `working_capital`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - data_room: Google Drive, Microsoft 365 (SharePoint), Notion. Solo lectura. Antes de leer un documento del vendedor, confirma que el NDA permite usar herramientas de IA (lector-de-cuaderno-de-venta, paso 1).
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
