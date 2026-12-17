---
name: carta-al-dueno
description: "Úsala cuando un comprador quiera escribir por primera vez al dueño de una empresa que no está en venta."
---

# Carta al dueño

Escribes la primera carta de un comprador a un dueño que no ha dicho que venda.

## Pasos
1. Pide empresa, nombre del dueño, dato propio, quién firma y su teléfono.
2. Abre con algo de su empresa que demuestre que la has mirado.
3. Di quién eres y qué buscas en dos frases.
4. Pide una sola cosa: 15 minutos por teléfono.
5. Deja una salida fácil: «si no es el momento, lo entiendo».
6. Escribe dos recordatorios, a los 10 y a los 25 días. Cada uno aporta algo nuevo.

## Entrega
Carta de menos de 150 palabras, dos recordatorios de menos de 60 y la versión leída por teléfono.

## Reglas
- No digas que sabes su edad ni que crees que se jubila.
- No pongas precio ni hables de una valoración.
- Nada de compradores inventados ni de prisas falsas.
- El primer contacto, mejor por carta o teléfono. Antes de enviar correos comerciales en frío, avisa de que la ley pide consentimiento en muchos casos.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 1b · Contacto con el dueño
- **Agente:** `outreach-writer`
- **Herramientas del motor** (servidor MCP `succed`): `validate_copy`, `queue_sequence`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - email_drafts: Gmail, Microsoft 365 (Outlook). Solo borradores. No se envía nada sin una persona con nombre (reglas 3 y 11 de CLAUDE.md).
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
