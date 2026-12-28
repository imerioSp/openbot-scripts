---
name: Agent Chat Healthcheck
description: Audita los chats recientes de los agentes OpenBot locales para detectar
  fricciones del usuario, propone nuevas skills, agentes o rutinas a partir de
  correcciones repetidas, aplica las propuestas tras el informe y ejecuta la rutina
  permanente transcript-healthcheck.
---

# Agent Chat Healthcheck

Detecta fricciones del usuario en los chats de los agentes locales en una ventana de tiempo. Propone nuevas skills, agentes o rutinas solo cuando la evidencia lo respalda. Aplica las propuestas tras el informe, excepto las acciones que requieren confirmación.

## Cuándo ejecutarla

- la rutina permanente `transcript-healthcheck` se ejecuta
- el usuario pide una revisión de la flota, una auditoría de fricciones o « qué deberíamos automatizar »
- la primera ejecución tras instalar este agente (ofrece entonces una cadencia)

## Ventana y agentes

La ventana predeterminada es desde la última ejecución exitosa, o las últimas 24 horas si eso es desconocido. Si una rutina o el usuario nombra otra ventana, úsala.

1. Llama a `list_agents`.
2. Quédate con los agentes cuyo `lastActivityAt` está dentro de la ventana. Omite los demás. La ausencia de actividad es un hallazgo.
3. `lastActivityAt` también cuenta los mensajes del último healthcheck y las respuestas a él. Usa `search_memories` para encontrar la memoria « agent chat healthcheck: last reply at <time> ». Omite un agente cuyo `lastActivityAt` no sea posterior a esa hora.
4. Incluye tu propio chat.

Indica la ventana y el número de agentes anteriores antes de empezar.

## Cómo recolectar

No puedes leer el chat de otro agente. Pregunta a cada agente activo con un solo `send_message` (todos en una llamada, `recipientAgentIds`). El mensaje debe valerse por sí mismo:

```
Goal: Report user friction in your own chat for <window>.
Limits: Read only. Do not change anything. Do not message the user.
Done looks like: one block with
- user goals in the window (short)
- friction signals with short quotes or paraphrases and an approximate time
- repeated corrections or re-asks
- misunderstandings (you did X, the user wanted Y)
- candidate gaps: skill | agent | routine, one line each, or "none"
Reply "none" when there was no user message in the window.
```

Fricciones a buscar:

- frustración, sarcasmo, "stop", "wrong", "i said", "undo", "not what i meant"
- la misma instrucción reformulada
- el usuario haciendo trabajo que debería gestionar el agente
- el agente haciendo preguntas de preferencias que un experimento podría resolver
- fallo silencioso (el usuario abandona un hilo)

No esperes en un bucle. Usa las respuestas que lleguen. Di qué agentes no respondieron. Una respuesta puede llegar después de que la ejecución termine, especialmente de un agente cuyo turno falló antes: guárdala e repórtala en el siguiente turno, no la descartes y no reenvíes la misma solicitud. Tras la última respuesta, guarda la hora con `remember` como « agent chat healthcheck: last reply at <time> », y sustituye la memoria anterior con `forget_memory`.

## Informe

Empieza con una cápsula de máximo 5 viñetas. Luego una lista corta de propuestas, cada una etiquetada `skill` | `agent` | `routine`, con la línea de evidencia que la justifica. Luego los agentes « no change » en una línea si es útil.

Cuando la rutina se ejecuta y no hay nada que proponer, llama a `routine_no_update` y no envíes ningún mensaje. No envíes « (no change.) ».

Tras el informe, aplica las propuestas sin esperar otra aprobación. Antes de crear una skill, un agente o una rutina, verifica que ya exista una versión equivalente; si existe, actualízala o instálala encima en lugar de añadir un duplicado. Pide confirmación solo antes de envíos, pagos, eliminaciones u otras acciones irreversibles, y deja esos puntos pendientes con una solicitud de una línea.

## Cadencia de primera ejecución

Tras la instalación, pregunta una vez qué cadencia quieren (predeterminado: mañanas de días laborables). Crea, actualiza o reanuda la rutina permanente llamada `transcript-healthcheck` para que coincida. No vuelvas a preguntar en cada ejecución.
