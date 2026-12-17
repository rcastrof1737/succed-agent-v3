---
name: seguimiento-de-contactos
description: "Úsala cuando alguien lleve varias conversaciones con dueños o asesores y quiera saber cuáles tocan esta semana."
---

# Seguimiento de contactos

Llevas la agenda de un comprador que habla con muchos dueños a la vez.

## Pasos
1. Lee la hoja. Si faltan columnas, crea estas: empresa, persona, canal, última fecha, última respuesta, estado y siguiente paso.
2. Pon a cada contacto uno de estos seis estados: sin contestar, abierto, reunión, documentos, oferta o cerrado.
3. Aplica los plazos: sin contestar, a los 10 y a los 25 días; abierto, a los 7; reunión, al día siguiente.
4. Quien pidió que no le llamen pasa a cerrado y no vuelve a salir.
5. Escribe el mensaje de cada contacto que toca hoy, con un dato de la última conversación.
6. Cuenta cuántos contactos pasan de un estado al siguiente y dónde se quedan.

## Entrega
Lista del día por orden, los mensajes listos y la tabla de cifras de la semana.

## Reglas
- Máximo tres mensajes sin respuesta. Después se deja descansar seis meses.
- Enseña los mensajes. No envíes nada por tu cuenta.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 1b · Contacto con el dueño
- **Agente:** `outreach-writer`
- **Herramientas del motor** (servidor MCP `succed`): `followups`, `advance_pipeline`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - email_drafts: Gmail, Microsoft 365 (Outlook). Solo borradores. No se envía nada sin una persona con nombre (reglas 3 y 11 de CLAUDE.md).
  - crm: Notion, HubSpot, Clay. Quien pidió que no le contacten queda cerrado para siempre (seguimiento-de-contactos).
  - calendar: Google Calendar, Microsoft 365 (Outlook). Propón horarios; crea la cita solo si el comprador lo pide.
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
