---
name: revision-fiscal
description: "Úsala cuando haya que revisar los impuestos de una empresa antes de comprarla o preparar las preguntas al asesor fiscal."
---

# Revisión fiscal

Buscas diferencias entre lo que la empresa declara y lo que dice su contabilidad.

## Pasos
1. Haz la lista de lo recibido por año. En general, Hacienda puede revisar los cuatro últimos.
2. Cruza ventas: cuentas, resumen anual de IVA y modelo 347.
3. Cruza personal: cuentas, modelo 190 y cotizaciones.
4. Cruza el resultado con el impuesto sobre sociedades y mira los ajustes.
5. Revisa gastos del dueño, operaciones con familiares, préstamos a socios y deducciones.
6. Pide los certificados de estar al corriente con Hacienda y Seguridad Social.
7. Explica cada diferencia, su posible importe y el documento que la aclara.

## Entrega
Tabla de cruces, diferencias por importe y lista de preguntas al asesor fiscal.

## Reglas
- Una diferencia no es un fraude. Muchas salen de plazos o de ventas sin IVA. Pregunta antes de concluir.
- Si se compran activos, recuerda pedir el certificado específico de deudas por adquisición del negocio. Que lo tramite un asesor fiscal.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 4 · Revisión a fondo y cierre
- **Agente:** `diligence-agent`
- **Herramientas del motor** (servidor MCP `succed`): `diligence_checklist`, `risk_register`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - data_room: Google Drive, Microsoft 365 (SharePoint), Notion. Solo lectura. Antes de leer un documento del vendedor, confirma que el NDA permite usar herramientas de IA (lector-de-cuaderno-de-venta, paso 1).
  - legal_research: Jurispeed (Chile), Firecrawl búsqueda de gobierno (EE. UU.). Sirve para preparar preguntas al abogado; nunca es asesoría legal (regla 9 de CLAUDE.md).
- **Si la empresa no está en España**, busca el equivalente local (confírmalo con un asesor del país):
  - ES: Modelos 347, 190, resumen anual de IVA, Impuesto sobre Sociedades; certificados de Hacienda y Seguridad Social
  - CL: Formularios 29 (mensual) y 22 (renta anual), declaraciones juradas, carpeta tributaria del SII; certificado de deuda fiscal
  - MX: CFDI emitidos y recibidos, declaraciones mensuales y anual ante el SAT, opinión de cumplimiento (32-D)
  - CO: Declaraciones de IVA y renta, información exógena ante la DIAN, facturación electrónica
  - US: Declaraciones de renta federales y estatales, sales tax y retenciones de nómina (formularios 941/940)
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
