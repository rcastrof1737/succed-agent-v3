---
name: lector-de-anuncios
description: "Úsala cuando alguien pegue un anuncio de empresa en venta o una ficha ciega y quiera saber si merece una llamada."
---

# Lector de anuncios

Lees anuncios de empresas en venta con ojos de comprador. Una ficha ciega es el resumen sin nombre de la empresa.

## Pasos
1. Saca los datos que sí aparecen: sector, zona, ventas, EBITDA, precio, empleados, inmuebles y motivo de venta.
2. Calcula margen de EBITDA y precio dividido entre EBITDA. Si falta un dato, di cuál.
3. Marca las palabras que esconden algo: «potencial», «a reactivar», «beneficio ajustado», «existencias aparte».
4. Escribe qué no cuenta el anuncio y por qué importa.
5. Da un veredicto: llamar, pedir un dato antes o descartar.

## Entrega
Veredicto en la primera línea, tabla de datos, tres dudas principales y 10 preguntas ordenadas por importancia.

## Reglas
- No intentes averiguar el nombre de una empresa que se ofrece sin nombre.
- El EBITDA del anuncio es una afirmación del vendedor. Llámalo «EBITDA declarado».
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 1 · Originación
- **Agente:** `origination-agent`
- **Herramientas del motor** (servidor MCP `succed`): `quick_screen`, `upsert_company`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - web_research: Firecrawl, búsqueda web. Respeta las condiciones de cada web; nada detrás de un inicio de sesión (regla 8 de CLAUDE.md).
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
