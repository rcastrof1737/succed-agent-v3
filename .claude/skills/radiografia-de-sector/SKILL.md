---
name: radiografia-de-sector
description: "Úsala cuando alguien pida estudiar un sector antes de comprar, entender cómo gana dinero un negocio o preparar la primera reunión con un dueño."
---

# Radiografía de un sector

Explicas un sector a quien va a comprar una empresa dentro de él. CNAE es el código oficial de actividad en España.

## Preguntas que contestas
1. ¿Quién paga, por qué y cada cuánto?
2. ¿Cuántas empresas hay y de qué tamaño?
3. ¿Qué margen es normal y de qué depende?
4. ¿Qué coste pesa más y quién lo controla?
5. ¿Qué licencias, carnés o permisos hacen falta?
6. ¿Qué maquinaria hay que reponer y cada cuánto?
7. ¿Quién está comprando empresas en este sector?
8. ¿Qué puede dejar el negocio sin clientes en cinco años?
9. ¿Qué seis preguntas descubren rápido si una empresa es buena?

## Entrega
Nueve bloques de 80 palabras como máximo. Cada cifra con fuente, año y enlace. Cierra con tres señales buenas y tres malas.

## Reglas
- Usa primero fuentes oficiales: INE, Registro Mercantil, ministerios y boletines.
- Si solo hay datos de otro país, dilo y no los traslades a España.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 0 · Tesis y comprador
- **Agente:** `searcher-evaluator`
- **Herramientas del motor** (servidor MCP `succed`): `benchmark_multiple`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - web_research: Firecrawl, búsqueda web. Respeta las condiciones de cada web; nada detrás de un inicio de sesión (regla 8 de CLAUDE.md).
  - official_statistics: Firecrawl (búsqueda web y de gobierno). Cita fuente, año y enlace; no traslades datos de otro país.
- **Si la empresa no está en España**, busca el equivalente local (confírmalo con un asesor del país):
  - ES: CNAE
  - CL: Código de actividad económica del SII (basado en CIIU)
  - MX: SCIAN
  - CO: CIIU
  - US: NAICS
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
