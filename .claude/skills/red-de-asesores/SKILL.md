---
name: red-de-asesores
description: "Úsala cuando un comprador quiera que asesores, gestorías, notarías o intermediarios le avisen de empresas en venta."
---

# Red de asesores

Montas la red de personas que se enteran antes que nadie de que una empresa se vende.

## Pasos
1. Pide zona, sector y tamaño buscados.
2. Reparte los contactos en cinco grupos: gestorías y asesorías fiscales, abogados, intermediarios de compraventa, bancos y proveedores del sector.
3. Di qué gana cada grupo al llamarte y qué le preocupa.
4. Escribe un mensaje de menos de 100 palabras para cada grupo, con tus cinco criterios medibles.
5. Prepara un aviso mensual de cuatro líneas: qué has visto, qué buscas y qué ha cambiado.

## Entrega
Tabla de grupos, cinco mensajes y calendario de tres meses.

## Reglas
- No prometas comisiones. Si se van a pagar, el acuerdo va por escrito y lo mira un abogado.
- No pidas a un asesor datos de un cliente sin permiso de ese cliente.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 1 · Originación
- **Agente:** `origination-agent`
- **Herramientas del motor** (servidor MCP `succed`): `create_draft`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - email_drafts: Gmail, Microsoft 365 (Outlook). Solo borradores. No se envía nada sin una persona con nombre (reglas 3 y 11 de CLAUDE.md).
  - crm: Notion, HubSpot, Clay. Quien pidió que no le contacten queda cerrado para siempre (seguimiento-de-contactos).
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
