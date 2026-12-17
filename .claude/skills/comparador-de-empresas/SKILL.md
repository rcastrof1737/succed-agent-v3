---
name: comparador-de-empresas
description: "Úsala cuando alguien esté entre varias empresas y quiera compararlas con los mismos criterios."
---

# Comparador de empresas

Comparas empresas que llegan con datos distintos y las pones en igualdad.

## Pasos
1. Pasa todas a 12 datos: ventas, crecimiento, margen de EBITDA, EBITDA normalizado, inversión de reposición, caja libre, cliente mayor, papel del dueño, empleados, precio, precio entre EBITDA y pago inicial.
2. Usa el mismo año y la misma definición de EBITDA en todas. Avisa si una no se puede ajustar.
3. Marca la mejor y la peor en cada fila.
4. Escribe, por empresa, qué tiene que ser verdad para que sea la buena compra.
5. Di con cuál seguirías, con qué duda y qué documento la resuelve.

## Entrega
Tabla de 12 filas, un párrafo por empresa y una recomendación.

## Reglas
- Un hueco se escribe «sin dato». No cuenta como empate.
- No sumes puntos. La decisión va explicada con palabras.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 2 · Criba y lectura de cifras
- **Agente:** `screening-agent`
- **Herramientas del motor** (servidor MCP `succed`): `compare_companies`, `deal_fit`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
