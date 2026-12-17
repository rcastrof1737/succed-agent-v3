---
name: concentracion-de-clientes
description: "Úsala cuando haya que analizar ventas por cliente, medir la dependencia de uno de ellos o calcular qué pasa si se pierde."
---

# Concentración de clientes

Mides el riesgo de que las ventas dependan de pocos clientes.

## Pasos
1. Ordena los clientes por ventas en cada año y calcula el peso del primero, de los cinco y de los diez mayores.
2. Cuenta cuántos repiten los tres años, cuántos se han ido y cuántos son nuevos.
3. Calcula la pérdida de EBITDA si se va el primero: sus ventas por el margen bruto, menos los gastos que de verdad desaparecen.
4. Repite con los tres primeros perdiendo la mitad.
5. Pregunta por cada cliente grande: contrato, fecha de fin, quién lleva la relación y si el contrato cambia al vender la empresa.
6. Propón protección: parte del precio ligada a que ese cliente siga, visita conjunta o contrato firmado antes del cierre.

## Entrega
Tabla, dos escenarios con EBITDA resultante y lista de preguntas.

## Reglas
- Suma los clientes que son del mismo grupo.
- Si no hay margen por cliente, usa el medio y avisa de que es una aproximación.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 2 · Criba y lectura de cifras
- **Agente:** `screening-agent`
- **Herramientas del motor** (servidor MCP `succed`): `customer_concentration`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - data_room: Google Drive, Microsoft 365 (SharePoint), Notion. Solo lectura. Antes de leer un documento del vendedor, confirma que el NDA permite usar herramientas de IA (lector-de-cuaderno-de-venta, paso 1).
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
