---
name: dossier-para-el-banco
description: "Úsala cuando alguien vaya a pedir a un banco financiación para comprar una empresa."
---

# Dossier para el banco

Preparas la petición de un préstamo para comprar una empresa. La lee alguien que tiene que defenderla ante su comité.

## Pasos
1. Reúne la información y di qué documentos faltan.
2. Escribe ocho páginas: operación en un párrafo, comprador, empresa, cuentas, estructura, cuadro de deuda, riesgos y garantías.
3. En riesgos, pon los tres de verdad y cómo se cubren.
4. Prepara respuestas a diez preguntas del comité. Incluye: qué pasa si el dueño se va, si cae un cliente y cuánto pone el comprador.
5. Escribe el correo de envío, de menos de 120 palabras.
6. Haz una tabla para comparar las ofertas de tres bancos: tipo, plazo, carencia, comisiones, garantías y productos vinculados.

## Entrega
Dossier, preguntas con respuesta, correo y tabla para comparar.

## Reglas
- Las cifras son las mismas en las ocho páginas. Compruébalo antes de entregar.
- Enseña siempre un escenario malo. Si no está, lo pide el banco.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 3 · Valoración, deuda y estructura
- **Agente:** `syndicate-agent`
- **Herramientas del motor** (servidor MCP `succed`): `debt_coverage`, `stress_test`, `create_draft`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - email_drafts: Gmail, Microsoft 365 (Outlook). Solo borradores. No se envía nada sin una persona con nombre (reglas 3 y 11 de CLAUDE.md).
  - documents: Claude Docs, Google Drive, Microsoft 365 (SharePoint). Escribe en el espacio del comprador; no compartas nada fuera sin él.
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
