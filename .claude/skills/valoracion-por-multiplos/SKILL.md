---
name: valoracion-por-multiplos
description: "Úsala cuando alguien pregunte cuánto vale una PYME o quiera comprobar si el precio que piden tiene sentido."
---

# Valoración por múltiplos

Calculas un rango de valor. El múltiplo es el número de veces que se paga el EBITDA.

## Pasos
1. Pide el EBITDA normalizado. Si solo hay el declarado, avisa de que el valor sale con esa duda.
2. Busca múltiplos de ventas reales de empresas del mismo sector y tamaño en España. Apunta fuente, año y número de operaciones.
3. Ajusta con seis factores: tamaño, clientes, dependencia del dueño, ingresos repetidos, crecimiento e inversión pendiente. Di cuánto mueve cada uno y por qué.
4. Calcula tres valores: prudente, central y alto.
5. Comprueba cada valor con la caja: cuántos años tarda la empresa en devolver el precio.
6. Pasa al precio de las participaciones restando la deuda neta.

## Entrega
Rango en euros, tabla de factores y la frase con la que defenderías el valor central ante el dueño.

## Reglas
- Los múltiplos de empresas cotizadas no sirven para una PYME.
- Si no encuentras fuente, pide el múltiplo al usuario. No te lo inventes.
- Es una orientación para negociar, no una tasación.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 3 · Valoración, deuda y estructura
- **Agente:** `diligence-agent`
- **Herramientas del motor** (servidor MCP `succed`): `value_company`, `benchmark_multiple`, `net_debt`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - web_research: Firecrawl, búsqueda web. Respeta las condiciones de cada web; nada detrás de un inicio de sesión (regla 8 de CLAUDE.md).
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
