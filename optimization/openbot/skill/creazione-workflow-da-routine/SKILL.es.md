---
name: creación-de-workflow-desde-rutina
description: "Convierte las rutinas activas en workflows de OpenBot: lista routine_id,
  título, hora/zona horaria, agentId e instrucción de cada rutina activa, pide al usuario
  crear el workflow en el chat (trigger, nodo agent, nodo output notify, aristas) y luego
  poner las rutinas originales en pausa. Úsalo para migrar rutinas sin duplicar las
  ejecuciones."
---

# Creación de workflow desde rutina

## Procedimiento

1. Lee tus propias rutinas
   - Ejecuta `openbot.list_routines` sin `agentId`.

2. Lee las rutinas de los otros agentes
   - Para cada agente propietario, obtén el `agentId` con `openbot.list_agents`.
   - Ejecuta `openbot.list_routines agentId=<id>` para cada agente.

3. Lee las rutinas de canal
   - Abre la base de datos de solo lectura `/data/.config/OpenBot/openbot.db`, tablas `projection_channel_routines` y `projection_agent_routines`.
   - Si no es accesible, señálalo en el informe.

4. Verifica los workflows existentes
   - Para cada rutina encontrada, ejecuta `openbot.read_workflow` con el título de la rutina.
   - Si ya existe un workflow con el mismo título, salta la conversión.

5. Convierte las rutinas aún no convertidas
   - Para cada una, lista al usuario: `routine_id`, título, hora, zona horaria, `agentId`, instrucción completa.
   - Pide al usuario que cree el workflow en el chat de OpenBot con `openbot.edit_workflow` sin `workflowId`, pasando:
     - `title` = nombre de la rutina
     - `trigger` = misma hora y zona horaria que la rutina
     - nodo `agent` = mismo `agentId` y misma instrucción que la rutina
     - nodo `output` = `target: notify`
     - `edges`: trigger → agent → output
   - Tras la creación del workflow, pon la rutina original en pausa:
     - propia → `openbot.update_routine active:false`
     - de otro agente → `openbot.send_message` al propietario pidiendo poner `active:false`, sin otras modificaciones
     - de canal → anotar «a hacerlo por una persona en el canal» (las modificaciones de rutinas de canal requieren una solicitud humana directa en el canal).

6. Reporta el resultado
   - Lista los workflows creados, las rutinas puestas en pausa, las solicitudes de pausa enviadas a los propietarios y las rutinas de canal bloqueadas a la espera de acción humana.

## Reglas

- No uses `openbot.edit_workflow` desde un agente: solo una persona directamente en el chat de OpenBot puede crear, borrar o ejecutar un workflow. No reintentes, la operación sigue denegada.
- No delegues a Configuratore: también es un agente y encuentra el mismo bloqueo.
- Lista todas las rutinas al usuario antes de pedir la creación de los workflows, para no saltar conversiones.
- Crea el workflow antes de poner en pausa la rutina original, para no dejar la ejecución descubierta.
- No modifiques las rutinas de canal desde un agente: requieren solicitudes humanas directas en el canal.
- No incluyas fechas, números de PR o de issue, citas del usuario, secretos ni datos personales en el informe.

## Resultado esperado y verificación

- Cada rutina activa tiene un workflow correspondiente con el mismo título, trigger, agente, instrucción y nodo output notify.
- Las rutinas originales convertidas están en pausa (`active:false`).
- El informe lista los workflows creados, las pausas hechas, las solicitudes enviadas a los propietarios y las rutinas de canal pendientes de acción humana.
