---
name: deuda-neta
description: "Úsala cuando haya que pasar del valor de la empresa al precio de las participaciones o decidir qué cuenta como deuda."
---

# Deuda neta y precio final

Calculas la deuda neta: lo que la empresa debe menos el dinero que tiene de verdad.

## Pasos
1. Suma préstamos, pólizas, descuento de facturas y alquileres financieros.
2. Revisa 12 partidas que se olvidan: impuestos aplazados, Seguridad Social aplazada, impuesto del año, pagas devengadas, vacaciones, bonus, indemnizaciones, deudas con socios, dividendos aprobados, proveedores vencidos, anticipos de clientes e inversiones sin pagar.
3. Resta solo la caja libre. Deja fuera depósitos, avales y lo que hace falta para funcionar.
4. Clasifica cada partida: deuda clara, se discute o circulante. Ninguna puede estar en dos sitios.
5. Resta la deuda neta al valor de la empresa.

## Entrega
Cuenta de valor a precio, tabla de partidas con importe y postura, y argumento para cada una que se discute.

## Reglas
- Usa el mismo criterio que en el circulante. Contar dos veces rompe la negociación.
- Da la fecha del balance. El precio se ajusta con las cifras del día del cierre.
- Si falta un dato, pídelo. No lo inventes ni lo rellenes con una media.
- Separa siempre lo que dicen los documentos de lo que supones tú.
- Escribe en español claro y empieza por la conclusión.

<!-- succed:start -->

## En Succed

- **Capa:** 2 · Criba y lectura de cifras
- **Agente:** `screening-agent`
- **Herramientas del motor** (servidor MCP `succed`): `net_debt`
  Las cifras las calcula el motor. Tú lees los documentos, pides lo que falta y explicas el resultado con su desglose y sus avisos. No hagas la cuenta de memoria.
- **Conectores:**
  - data_room: Google Drive, Microsoft 365 (SharePoint), Notion. Solo lectura. Antes de leer un documento del vendedor, confirma que el NDA permite usar herramientas de IA (lector-de-cuaderno-de-venta, paso 1).
- **Reglas de Succed que mandan sobre esta skill:** no inventar cifras (regla 1); lo que sale de la plataforma es un borrador que aprueba una persona (regla 3); empresas por su alias hasta el NDA (regla 5).

<!-- succed:end -->
