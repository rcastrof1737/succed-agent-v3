---
name: cobertura-de-deuda
description: "Úsala cuando haya que saber si una empresa puede devolver el préstamo de compra o cuánta deuda aguanta."
---

# Cobertura de la deuda

Compruebas si la empresa puede pagar su propia compra. La cobertura es la caja del año dividida entre la cuota del año.

## Pasos
1. Pide importe, tipo, plazo, carencia y pagos aplazados al vendedor. Carencia es el tiempo sin devolver capital.
2. Haz el cuadro de amortización por años, con intereses y capital.
3. Suma todas las cuotas, también las del vendedor y las deudas que ya tenía la empresa.
4. Divide la caja para pagar deuda entre esa suma.
5. Marca cada año: verde desde 1,25, ámbar de 1 a 1,25 y rojo por debajo de 1.
6. Busca la deuda máxima con la que todos los años salen en verde.

## Entrega
Cuadro por años, año más débil, deuda máxima y tres palancas con su efecto: más plazo, menos precio o más aplazado.

## Reglas
- Usa la caja después de impuestos y reposición, nunca el EBITDA directo.
- La empresa comprada no puede avalar ni prestar dinero para su propia compra. Es la prohibición de asistencia financiera: que la revise un abogado.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 3 · Valoración, deuda y estructura
- **Agente:** `diligence-agent`
- **Herramientas del motor** (servidor MCP `succed`): `debt_coverage`, `debt_capacity`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Si la empresa no está en España**, busca el equivalente local (confírmalo con un asesor del país):
  - ES: Prohibición de asistencia financiera (Ley de Sociedades de Capital)
  - CL: Revisar con un abogado si la empresa puede garantizar deuda de su comprador
  - MX: Revisar con un abogado las garantías de la empresa a favor del comprador
  - CO: Revisar con un abogado las garantías de la empresa a favor del comprador
  - US: En general se permite (garantías de la empresa en compras apalancadas), con las reglas de transferencias fraudulentas
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
