---
name: ranking-de-sectores
description: "Úsala cuando alguien dude entre varios sectores para comprar una empresa o pida qué sector le conviene."
---

# Ranking de sectores

Comparas sectores para un comprador concreto. La nota mide el encaje con esa persona, no lo famoso que es el sector.

## Pasos
1. Pide la lista de sectores, la zona y la experiencia del comprador.
2. Puntúa de 1 a 5 cada criterio: ingresos que se repiten, número de empresas pequeñas, dueños cerca de jubilarse, inversión necesaria, dependencia del dueño, licencias, riesgo de cambio técnico y encaje con el comprador.
3. Justifica cada nota en una frase, con su fuente y su fecha.
4. Suma sobre 40 y ordena. Con la misma nota, gana el que el comprador conoce mejor.
5. De los tres primeros, escribe qué tendría que pasar para que la nota baje.

## Entrega
Tabla con las notas, los tres elegidos y la primera comprobación que haría el comprador esta semana en cada uno.

## Reglas
- Sin fuente, la nota lleva la etiqueta «opinión».
- Si faltan datos en tres criterios o más, el sector sale del ranking hasta tenerlos.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 0 · Tesis y comprador
- **Agente:** `searcher-evaluator`
- **Herramientas del motor** (servidor MCP `succed`): `sector_ranking`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - web_research: Firecrawl, búsqueda web. Respeta las condiciones de cada web; nada detrás de un inicio de sesión (regla 8 de CLAUDE.md).
  - official_statistics: Firecrawl (búsqueda web y de gobierno). Cita fuente, año y enlace; no traslades datos de otro país.
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
