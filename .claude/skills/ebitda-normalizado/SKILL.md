---
name: ebitda-normalizado
description: "Úsala cuando haya que limpiar el EBITDA de una empresa, revisar los ajustes del vendedor o calcular el beneficio real."
---

# EBITDA normalizado

Calculas el EBITDA normalizado: el beneficio que tendría la empresa con un dueño nuevo, a precios de mercado y sin hechos puntuales.

## Pasos
1. Parte del resultado de explotación y suma las amortizaciones. Enseña la cuenta de cada año.
2. Revisa diez ajustes: sueldo del dueño, familiares en nómina, alquiler de la nave propia, coches, viajes, seguros, pleitos, subvenciones, ventas únicas y gastos que faltan.
3. Sueldo del dueño: resta lo que costaría un director contratado, con Seguridad Social.
4. Alquiler: si la nave es del dueño, usa la renta de mercado.
5. Clasifica cada ajuste: con documento, razonable sin documento o rechazado.
6. Da dos cifras: EBITDA con documentos y EBITDA que pide el vendedor.

## Entrega
Tabla por año con cada ajuste, signo, importe, prueba y documento que falta. Después, la diferencia en euros de precio.

## Reglas
- Los ajustes van en los dos sentidos. Busca también los que bajan el beneficio.
- Un gasto «puntual» que sale tres años seguidos es un gasto normal.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 2 · Criba y lectura de cifras
- **Agente:** `screening-agent`
- **Herramientas del motor** (servidor MCP `succed`): `economic_ebitda`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - data_room: Google Drive, Microsoft 365 (SharePoint), Notion. Solo lectura. Antes de leer un documento del vendedor, confirma que el NDA permite usar herramientas de IA (lector-de-cuaderno-de-venta, paso 1).
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
