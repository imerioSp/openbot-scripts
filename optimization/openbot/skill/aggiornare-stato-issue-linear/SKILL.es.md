---
name: Actualizar estado de issues en Linear
description: Actualiza el estado de las issues en Linear usando primero el
  conector Composio, que aplica correctamente los cambios de estado; si no está
  disponible o no logra, delega la operación a Orchestratore. Úsala cuando debas
  mover issues de estado en Linear (Done, In Progress u otro).
---

# Actualizar estado de issues en Linear

## Procedimiento
1. Determina con precisión la issue y el estado de destino (ej. Done, In Progress, Backlog) y reúne la evidencia que justifica el cambio.
2. Prueba **primero** el conector **Composio** para actualizar el estado de la issue. Usa la herramienta de actualización de issues puesta a disposición por el conector y fija el estado deseado.
3. Tras la llamada, **relee la issue** y verifica que el estado aplicado corresponda al solicitado.
4. Si el conector no está disponible, no expone el estado solicitado o la modificación no se aplica, **no insistas con la API directa de Linear** y pasa al punto 5.
5. Pide a **Orchestratore** que actualice el estado de la issue, indicando la issue, el estado actual, el estado de destino y el motivo; proporciona la evidencia reunida.
6. Cierra reportando explícitamente qué issues se han actualizado, cuáles quedan por actualizar y a quién se delegó la operación.

## Reglas y trampas
- No uses la API directa de Linear para cambiar el estado: la operación de actualización no aplica `status`, `statusType` ni `completedAt`, así que la issue permanece en el estado anterior aunque la llamada parezca haber funcionado.
- Verifica siempre el estado releyendo la issue después de cada modificación: una respuesta positiva no garantiza que el campo se haya aplicado.
- No sorteees la ausencia del conector con intentos repetidos en la API directa: pasa de inmediato a Orchestratore para evitar dejar la issue en un estado erróneo.
- Cuando delegues, haz la solicitud autosuficiente: issue, estado de destino, motivo y evidencia, así Orchestratore puede actuar sin comprobaciones adicionales.

## Resultado esperado y verificación
El resultado solo es válido si el estado de la issue en Linear está **efectivamente cambiado** y verificado con una relectura. En caso contrario, la solicitud a Orchestratore debe enviarse y la situación debe reportarse con claridad al usuario: qué se ha actualizado, qué queda abierto y quién se encarga.
