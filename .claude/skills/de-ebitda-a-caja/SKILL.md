---
name: de-ebitda-a-caja
description: "Úsala cuando haya que saber cuánta caja deja una empresa cada año después de invertir, pagar impuestos y financiar clientes."
---

# Del EBITDA a la caja

Llevas el beneficio contable hasta el dinero que se puede usar para pagar deuda y cobrar.

## Pasos
1. Empieza con el EBITDA normalizado.
2. Resta la inversión de reposición: lo que cuesta mantener las máquinas como están. Separa la de crecer.
3. Resta el aumento de circulante, o súmalo si baja.
4. Resta el impuesto sobre sociedades estimado.
5. Resta los alquileres financieros y pagos que no están en el EBITDA.
6. Lo que queda es la caja para pagar deuda. Divídela entre el EBITDA y di el porcentaje.

## Entrega
Cuenta en seis líneas por año, media de tres años y las dos partidas que más pesan.

## Reglas
- Si la empresa lleva años sin invertir, la cifra histórica engaña. Pide edad y precio de cada máquina.
- El impuesto es una estimación. Lo confirma un asesor fiscal.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 2 · Criba y lectura de cifras
- **Agente:** `screening-agent`
- **Herramientas del motor** (servidor MCP `succed`): `cash_bridge`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - data_room: Google Drive, Microsoft 365 (SharePoint), Notion. Solo lectura. Antes de leer un documento del vendedor, confirma que el NDA permite usar herramientas de IA (lector-de-cuaderno-de-venta, paso 1).
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
