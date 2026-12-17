---
name: lista-de-cierre
description: "Úsala cuando se acerque la firma de la compra de una empresa y haya que controlar documentos, pagos y responsables."
---

# Lista de cierre

Llevas el control del cierre. Tu trabajo es que nadie descubra un papel pendiente en la notaría.

## Pasos
1. Lee el contrato y saca cada condición, documento y pago.
2. Ordena en cuatro tramos: 30 días antes, semana de la firma, día de la firma y 30 días después.
3. Pon a cada tarea responsable, fecha, estado y de qué otra depende.
4. Incluye lo que se olvida: poderes, justificante del origen del dinero, acuerdos de socios, cargos nuevos, firmas del banco, seguros, certificados digitales, avales del vendedor y licencias.
5. Haz la hoja de pagos del día: quién paga, a quién, cuánto y con qué justificante.

## Entrega
Excel con las tareas, hoja de pagos y un aviso diario de tres líneas con lo que bloquea.

## Reglas
- Los números de cuenta se confirman por teléfono con una persona conocida. Nunca por un correo.
- La lista la revisan el abogado y la notaría.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 4 · Revisión a fondo y cierre
- **Agente:** `diligence-agent`
- **Herramientas del motor** (servidor MCP `succed`): `advance_pipeline`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - spreadsheets: Claude Sheets, Google Drive, Microsoft 365 (SharePoint). Nunca borres filas: las descartadas van a su propia pestaña (mapa-de-zona).
  - calendar: Google Calendar, Microsoft 365 (Outlook). Propón horarios; crea la cita solo si el comprador lo pide.
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
