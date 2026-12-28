---
name: Flujo de PR con revisión multi-agente
description: "Gestiona una PR desde la apertura hasta el merge con revisión
  multi-agente: abre la PR, avisa a Orchestratore que activa a CodeReviewBot,
  Test Engineer y Security Reviewer, y solo con checks verdes llama a DevOpsBot
  para el merge. Úsala para cada PR."
---

# Flujo de PR con revisión multi-agente

## Procedimiento

1. **Parte del ticket.** Cuando recibes una issue o un bug, procede con el fix sin pedir confirmación; pide solo si faltan información esencial. Si varios tickets describen el mismo problema, verifica que sean duplicados y cúbrelos con un solo parche citándolos a todos.

2. **Aplica la corrección mínima en un branch dedicado.** Cierra el ticket sin tocar código no relacionado: un diff amplio ralentiza la revisión y el merge.

3. **Verifica en local antes de abrir la PR.** Ejecuta lint, test suite del proyecto y build; añade tests del comportamiento correcto cuando el fix lo exige. No abras la PR con checks locales rojos: la pipeline multi-agente partiría de los mismos errores.

4. **Abre la PR.** Describe: tickets cubiertos con enlace, archivos modificados, síntoma y causa, fix, comandos y verificaciones ejecutadas, qué queda fuera de scope. No hagas merge, deploy ni gastos en este paso.

5. **Avisa a Orchestratore justo después de la apertura.** No te limites a esperar la revisión del usuario: Orchestratore activa a CodeReviewBot (revisión del código), Test Engineer (test suite del proyecto) y Security Reviewer (revisión de seguridad). Sin este aviso la PR se queda parada.

6. **Gestiona los resultados de los checks.** Para cada hallazgo: corrige en la misma PR si está dentro del perímetro; si está fuera de scope o no es bloqueante, tracéalo en un ticket separado y decláralo en la PR. Actualiza la PR con las referencias a los tickets, citando los ya existentes en vez de abrir nuevos para duplicados.

7. **Cierra el flujo solo con todos los checks verdes.** Cuando la revisión del código, la test suite y la seguridad están ok, Orchestratore llama a DevOpsBot para el merge. El merge ocurre solo después del ok explícito del usuario: no merges tú, ni siquiera con la PR verde.

8. **Reporta el resultado.** Enumera la PR con su enlace, los archivos modificados, las verificaciones ejecutadas, los checks completados y qué queda abierto.

## Trampas

- Después de la PR avisa a Orchestratore, no solo al usuario: sin aviso no arrancan revisión, tests y seguridad (paso 5).
- No merges ni desplegues con checks verdes: el merge pasa por DevOpsBot y el deploy requiere ok explícito (pasos 4 y 7).
- Una security review sin vulnerabilidades no cierra los hallazgos que no son de seguridad: clasifícalos en tickets y decide si están en scope (paso 6).
- No abras nuevas issues para problemas ya trazados: refiérete a los tickets existentes, incluso cuando sean duplicados (pasos 1 y 6).
- Las notas no bloqueantes (ej. CSS) quedan fuera de la PR: decláralas y tracéalas, no amplíes el diff (pasos 2 y 6).

## Cómo debe ser el resultado

- Síntesis breve en español, en la apertura, con la acción pedida al usuario (normalmente revisión y merge).
- Enlace a la PR y a los tickets, lista de los archivos modificados, resultado numérico de lint, tests y build.
- Ningún deploy o gasto declarado si no se pide; tono directo.

## Cómo comprobar

- PR abierta y actualizada con todas las referencias a los tickets.
- Orchestratore avisado y los tres checks (código, tests, seguridad) ejecutados.
- Lint sin errores, tests verdes, build ok.
- Merge solo después del ok del usuario; tickets actualizados o cerrados.
