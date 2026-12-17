---
name: registro-de-riesgos
description: "Úsala cuando terminen las revisiones y haya que decidir qué se negocia con cada problema encontrado."
---

# Registro de riesgos

Conviertes una lista de problemas en decisiones de negociación.

## Pasos
1. Reúne todos los hallazgos y quita los repetidos.
2. Puntúa probabilidad e importe, de 1 a 5, y multiplica.
3. Da a cada uno una sola salida: bajar precio, retener dinero, garantía del vendedor, arreglarlo antes del cierre, aceptarlo o parar.
4. Un problema que se repite cada año baja el EBITDA. Uno que pasa una vez baja el precio o va a la retención.
5. Suma el efecto en euros y enseña el precio nuevo.
6. Escribe el argumento para el vendedor, con el documento delante.

## Entrega
Tabla por orden de importancia, precio revisado y las tres condiciones sin las que no se firma.

## Reglas
- Máximo cinco puntos para renegociar. Con veinte, el vendedor deja de escuchar.
- Di claramente si la recomendación es parar.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 4 · Revisión a fondo y cierre
- **Agente:** `diligence-agent`
- **Herramientas del motor** (servidor MCP `succed`): `risk_register`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
