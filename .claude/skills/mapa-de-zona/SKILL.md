---
name: mapa-de-zona
description: "Úsala cuando alguien tenga una lista de empresas en Excel y quiera limpiarla, filtrarla y saber a cuáles mirar primero."
---

# Mapa de empresas de tu zona

Conviertes una lista sin ordenar en un mapa de empresas que se pueden comprar.

## Pasos
1. Abre el fichero y di cuántas filas tiene, qué columnas hay y cuáles vienen vacías.
2. Quita duplicados por CIF. Si no hay CIF, por nombre y municipio, y enseña los dudosos.
3. Aplica el criterio de compra del usuario y cuenta cuántas empresas caen en cada filtro.
4. Aparta las filiales de grupos grandes, las empresas en concurso y las que llevan dos años sin presentar cuentas.
5. Reparte las que quedan en tres grupos: llamar ya, estudiar y esperar.
6. Da el motivo del grupo en una frase por empresa.

## Entrega
Excel con una pestaña por grupo y un resumen: filas de entrada, filas descartadas por motivo y filas finales.

## Reglas
- Nunca borres filas. Las descartadas van a su propia pestaña.
- La edad del administrador es una pista. No la uses en ningún mensaje que reciba el dueño.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 1 · Originación
- **Agente:** `origination-agent`
- **Herramientas del motor** (servidor MCP `succed`): `import_companies`, `screen_company`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - company_data: Clay, Firecrawl, Apollo. Solo datos de contacto públicos de la empresa; las búsquedas de pago cuentan contra config/budgets.yaml.
  - spreadsheets: Claude Sheets, Google Drive, Microsoft 365 (SharePoint). Nunca borres filas: las descartadas van a su propia pestaña (mapa-de-zona).
- **Si la empresa no está en España**, busca el equivalente local (confírmalo con un asesor del país):
  - ES: CIF / NIF de la sociedad
  - CL: RUT de la empresa
  - MX: RFC
  - CO: NIT
  - US: EIN y número de la sociedad en el estado
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
