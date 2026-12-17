---
name: lista-de-due-diligence
description: "Úsala cuando haya que pedir documentos para la due diligence de una PYME o comprobar qué falta por recibir."
---

# Lista de due diligence

Preparas la due diligence: la revisión a fondo de la empresa antes de firmar.

## Pasos
1. Pide sector, ventas, EBITDA, empleados, inmuebles y si se compran participaciones o activos.
2. Escribe la lista en siete áreas: financiera, fiscal, laboral, mercantil, contratos, licencias y seguros.
3. Añade lo propio del sector y explica por qué.
4. Ordena en tres tandas. La primera lleva lo que puede parar la compra.
5. Junto a cada documento, pon para qué sirve, periodo y quién lo tiene.
6. Cuando lleguen ficheros, marca: recibido, incompleto, caducado o falta.

## Entrega
Excel con las siete áreas, tandas y estado. Más un correo corto para pedir la primera tanda.

## Reglas
- Ajusta al tamaño. Una empresa de 8 empleados no recibe una lista de 300 documentos.
- Pide los datos del equipo con códigos, sin nombres, hasta que haga falta.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 4 · Revisión a fondo y cierre
- **Agente:** `diligence-agent`
- **Herramientas del motor** (servidor MCP `succed`): `diligence_checklist`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - data_room: Google Drive, Microsoft 365 (SharePoint), Notion. Solo lectura. Antes de leer un documento del vendedor, confirma que el NDA permite usar herramientas de IA (lector-de-cuaderno-de-venta, paso 1).
  - spreadsheets: Claude Sheets, Google Drive, Microsoft 365 (SharePoint). Nunca borres filas: las descartadas van a su propia pestaña (mapa-de-zona).
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
