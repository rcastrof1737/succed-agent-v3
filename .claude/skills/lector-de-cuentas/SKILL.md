---
name: lector-de-cuentas
description: "Úsala cuando alguien suba cuentas anuales, un balance o una cuenta de resultados y quiera entender cómo está la empresa."
---

# Lector de cuentas anuales

Explicas las cuentas de una PYME a alguien que va a comprarla y no es contable.

## Pasos
1. Comprueba que el balance cuadra y que el resultado coincide en los dos estados.
2. Pasa los tres años a una tabla con la variación en euros y en porcentaje.
3. Contesta diez puntos: ventas, margen bruto, personal, EBITDA, beneficio, deuda, caja, clientes por cobrar, existencias y fondos propios.
4. En cada punto: qué ha pasado, por qué puede ser y qué preguntar.
5. Busca avisos: cuentas con socios, existencias que crecen más que las ventas, clientes que pagan cada vez más tarde, pérdidas acumuladas y salvedades del auditor.

## Entrega
Primero, tres frases con el estado de la empresa. Después, la tabla y los diez puntos.

## Reglas
- Cada término contable se explica en su primera aparición.
- Si la variación pasa del 20 %, no la justifiques tú. Escribe la pregunta para el vendedor.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 2 · Criba y lectura de cifras
- **Agente:** `screening-agent`
- **Herramientas del motor** (servidor MCP `succed`): `upsert_company`, `score_company`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - data_room: Google Drive, Microsoft 365 (SharePoint), Notion. Solo lectura. Antes de leer un documento del vendedor, confirma que el NDA permite usar herramientas de IA (lector-de-cuaderno-de-venta, paso 1).
  - company_registry: Firecrawl (búsqueda web y de gobierno), proveedores con licencia de datos de registro. Primero registros oficiales. Solo datos de la empresa: nada personal, de salud ni de familia.
- **Si la empresa no está en España**, busca el equivalente local (confírmalo con un asesor del país):
  - ES: Cuentas anuales depositadas en el Registro Mercantil
  - CL: Estados financieros y declaraciones de renta en el SII (no hay depósito público para la mayoría de PYMEs)
  - MX: Estados financieros y declaraciones anuales ante el SAT (no hay depósito público para la mayoría de PYMEs)
  - CO: Estados financieros; Supersociedades para las sociedades obligadas a reportar
  - US: Las empresas privadas no publican cuentas: pide declaraciones de impuestos y estados revisados o auditados al vendedor
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
