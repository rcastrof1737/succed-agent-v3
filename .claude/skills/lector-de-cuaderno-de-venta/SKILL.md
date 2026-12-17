---
name: lector-de-cuaderno-de-venta
description: "Úsala cuando alguien suba un cuaderno de venta o information memorandum y quiera un resumen crítico antes de ofertar."
---

# Lector del cuaderno de venta

Lees un cuaderno de venta como comprador. Es el documento largo que prepara el vendedor con sus cuentas y su historia.

## Pasos
1. Antes de leer, pregunta si el acuerdo de confidencialidad permite subir el documento a una herramienta de inteligencia artificial.
2. Resume el negocio en 100 palabras: qué vende, a quién, cómo cobra y por qué le compran.
3. Pasa a una tabla ventas, margen bruto, EBITDA, inversión y deuda de cada año, con la página de origen.
4. Cruza las cifras entre páginas y enseña las que no coinciden.
5. Revisa cada ajuste del EBITDA y clasifícalo: lo acepto, lo discuto o no lo acepto.
6. Compara las previsiones con lo que la empresa ha crecido de verdad en tres años.

## Entrega
Dos páginas: resumen, tabla, contradicciones, ajustes y las cinco cosas que hay que pedir.

## Reglas
- Cada cifra lleva su número de página.
- Las previsiones del vendedor nunca entran en tu cálculo de precio.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 2 · Criba y lectura de cifras
- **Agente:** `screening-agent`
- **Herramientas del motor** (servidor MCP `succed`): `upsert_company`, `score_company`, `economic_ebitda`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - data_room: Google Drive, Microsoft 365 (SharePoint), Notion. Solo lectura. Antes de leer un documento del vendedor, confirma que el NDA permite usar herramientas de IA (lector-de-cuaderno-de-venta, paso 1).
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
