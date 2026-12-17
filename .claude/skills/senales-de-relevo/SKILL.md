---
name: senales-de-relevo
description: "Úsala cuando alguien quiera saber si el dueño de una empresa podría estar abierto a vender, sin preguntárselo todavía."
---

# Señales de relevo

Buscas señales públicas de falta de relevo. Das probabilidades, nunca certezas.

## Señales que revisas
1. Administrador único desde hace más de 25 años.
2. Ningún familiar en cargos ni en la web.
3. Ventas planas o en bajada tres años seguidos.
4. Inversión muy por debajo de la amortización.
5. Web sin cambios desde hace años.
6. Nave o local en venta o alquiler.
7. Reparto de dividendos alto y sin proyectos nuevos.
8. Ceses, ampliaciones o cambios de objeto recientes en el Registro Mercantil.

## Pasos
1. Marca cada señal: sí, no o sin dato, con su fuente.
2. Busca la explicación contraria. Unas ventas planas también salen de una obra grande que acabó.
3. Clasifica en alta, media o baja, y di qué dato cambiaría la clasificación.

## Entrega
Ficha de media página por empresa, con las ocho señales y la primera pregunta que harías al dueño.

## Reglas
- No busques datos personales, de salud ni de familia fuera de los registros públicos de la empresa.
- Con menos de cuatro señales comprobadas, la respuesta es «no se sabe».
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 1 · Originación
- **Agente:** `origination-agent`
- **Herramientas del motor** (servidor MCP `succed`): `succession_signals`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - company_registry: Firecrawl (búsqueda web y de gobierno), proveedores con licencia de datos de registro. Primero registros oficiales. Solo datos de la empresa: nada personal, de salud ni de familia.
  - web_research: Firecrawl, búsqueda web. Respeta las condiciones de cada web; nada detrás de un inicio de sesión (regla 8 de CLAUDE.md).
- **Si la empresa no está en España**, busca el equivalente local (confírmalo con un asesor del país):
  - ES: Registro Mercantil y BORME
  - CL: Registro de Empresas y Sociedades, Conservador de Bienes Raíces (Registro de Comercio) y Diario Oficial
  - MX: Registro Público de Comercio y SIEM
  - CO: RUES (cámaras de comercio)
  - US: Registro de sociedades del Secretary of State de cada estado
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
