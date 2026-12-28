---
name: Mejoras de agentes paso a paso
description: Escanea varios agentes, recoge las necesidades con un cuestionario por lotes y aplica de inmediato las mejoras; instala los conectores MCP pedidos solo en los agentes que los pidieron y cierra distinguiendo el hecho de lo que requiere el acceso del usuario. Úsala para revisar u optimizar varios agentes partiendo de un informe, un healthcheck, una auditoría o una ronda de necesidades.
---

## Procedimiento

### 1. Recoge el contexto
- Define el ámbito del escaneo (qué agentes incluir).
- Lista los agentes del ámbito y lee el perfil completo de cada uno con las herramientas de lectura/listado disponibles.
- Si la ronda es un control de necesidades, envía el cuestionario con `openbot.send_message` en lotes de máximo 32 destinatarios (límite de la herramienta), con `expectsReply` true y `replyToMessageId` null; recoge de las respuestas las peticiones de conectores y las motivaciones.
- Regla: no superar los 32 destinatarios por mensaje, porque el resto sería rechazado o perdido.
- Regla: no modificar nada durante la recogida, porque el diagnóstico debe estar completo antes de decidir.

### 2. Analiza y presenta todas las propuestas
- Examina cada perfil en: rol y límites, permisos y herramientas, skill/rutina, instrucciones obsoletas o redundantes, solapamientos con otros agentes.
- Presenta un informe único estructurado: problemas transversales, luego por cada agente (qué hace, problema, propuesta, impacto/riesgo).
- Indica explícitamente qué no se debe tocar y por qué.
- Regla: lista todas las propuestas antes de aplicar, porque el usuario debe ver el cuadro completo y no descubrir los cambios uno a uno.
- Punto de decisión: si la tarea es solo exploratoria, detente en el informe; si no, continúa al paso 3.

### 3. Aplica las mejoras en autonomía
- Tras el informe, aplica todas las mejoras surgidas sin esperar un ok: agentes, skill y rutinas. Vale también para las mejoras de un healthcheck.
- Ordena las intervenciones por prioridad o riesgo y procede con una intervención coherente a la vez, pero encadenadas, sin confirmaciones intermedias.
- Para cada intervención usa la herramienta de actualización adecuada y limítala a lo que la propuesta prevé.
- Para los conectores pedidos: instala los servidores MCP y asígnalos solo a los agentes que los pidieron, no a todos; si la asignación pasa por Marketplace > Apps, prepara el mapa peticiones-agentes y deja la asignación al usuario.
- Regla: asignar un conector a todos aumenta superficie y ruido, así que limítalo a los solicitantes.
- Cuando actualices las reglas de los tools de varios agentes, escribe en cada `AGENTS.md` un bloque delimitado por marcadores y regenerlo con el script idempotente `scripts/update-agent-tool-rules.py`, así las rondas siguientes no duplican las instrucciones.
- Antes de modificar los archivos existentes haz un backup; crea `AGENTS.md` si falta. Parte de las asignaciones reales de los conectores, así cada agente recibe solo las líneas de uso de los tools que tiene de verdad.
- Regla: regenera el bloque con el script en vez de añadir texto a mano, porque un bloque idempotente evita duplicados e instrucciones contradictorias.
- Si una entrada requiere un envío, un pago, una eliminación, una acción irreversible o una credencial, suspende solo esa y continúa con las otras.
- Para las alternativas equivalentes elige tú y anota la elección en el resumen.
- Pide solo por envíos, pagos, eliminaciones, acciones irreversibles o credenciales faltantes.
- Regla: no te detengas a pedir confirmación para trabajo reversible ni propongas un menú de elección, porque la autonomía es el comportamiento esperado y toda confirmación ralentiza sin añadir información.

### 4. Verifica cada intervención
- Tras la aplicación, vuelve a leer el perfil actualizado cuando sea posible.
- Comprueba que el perfil refleje solo el cambio previsto y no modificaciones colaterales.
- Si has actualizado las reglas de los tools, comprueba que el bloque gestionado aparezca una sola vez y contenga solo los conectores asignados a ese agente.
- Si la verificación falla, corrige la intervención o señala el bloqueo con el motivo; no lo amplíes.
- Regla: verifica antes de pasar a la siguiente, porque un error no detectado se propaga.

### 5. Resume en cuatro grupos
- Cierra siempre con cuatro grupos explícitos:
  - **Aplicado**: intervenciones hechas y verificadas.
  - **Ya cubierto**: propuestas satisfechas por trabajo previo.
  - **Delegado**: entradas enviadas a otro agente u owner y en espera de respuesta.
  - **Bloqueado**: entradas suspendidas, con lo que falta para desbloquearlas (confirmación para una acción irreversible, credencial o límite técnico).
- Separa siempre lo que está hecho de lo que requiere el acceso del usuario: sign-in, claves, Marketplace > Apps, Computer Use; pon estas últimas en **Bloqueado** con la acción requerida.
- Indica la próxima acción solo si queda algo abierto.
- Regla: no repitas propuestas ya cerradas, porque el resumen debe seguir breve y legible.

### 6. Retoma tras una interrupción
- Si te interrumpes o te reanudan, parte del resumen o del estado guardado y continúa con las entradas no concluidas.
- No reejecutes lo ya aplicado y no reinicies el escaneo desde cero.
- Regla: retomar desde el estado evita duplicados y pérdidas de trabajo.

## Resultado esperado
- Escaneo legible con propuestas priorizadas y justificadas.
- Todas las mejoras aplicables aplicadas sin confirmaciones inútiles.
- Conectores MCP instalados y asignados solo a los agentes que los pidieron.
- Reglas de los tools actualizadas en un bloque único e idempotente, sin duplicados.
- Resumen final en cuatro grupos: aplicado, ya cubierto, delegado, bloqueado.
- Ninguna intervención duplicada tras una reanudación.

## Verificación
- Antes de aplicar: cada modificación deriva del informe o de una petición explícita de aplicar todas las mejoras.
- Tras cada modificación: el perfil refleja solo el cambio previsto.
- Tras la actualización de las reglas de los tools: cada `AGENTS.md` tiene un solo bloque gestionado, regenerado por el script, con las únicas líneas de los conectores asignados a ese agente.
- Tras la ronda de necesidades: el cuestionario se envió en lotes de máximo 32 destinatarios y cada conector instalado está asignado solo a quien lo pidió.
- Al final del trabajo: los cuatro grupos están presentes, cada entrada bloqueada dice qué falta y lo que requiere el acceso del usuario está separado de lo que está hecho.
- Tras una reanudación: ninguna entrada ya aplicada se repite.