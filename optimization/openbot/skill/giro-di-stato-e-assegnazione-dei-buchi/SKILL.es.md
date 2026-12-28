---
name: Ronda de estado y asignación de los huecos
description: "Realiza una ronda de estado sobre un proyecto o canal: recoge el estado de todas las fuentes en solo lectura, deduplica, asigna solo los huecos reales con un mensaje completo por bot, actualiza el documento de estado solo si cambia algo y reporta solo novedades; si no hay nada nuevo, no envíes mensajes. Úsalo para rondas de estado recurrentes (diarias o a petición) sobre cualquier proyecto."
---

# Ronda de estado y asignación de los huecos

Procedimiento genérico para una ronda de estado recurrente: entender dónde está el trabajo, qué falta y quién lo toma, sin duplicar lo que ya está cubierto.

## Cuándo usarla

- Routine o workflow de estado diario sobre un proyecto o canal.
- Petición explícita de «estado del proyecto» o «quién tiene qué».
- Después de una auditoría que ha detectado puntos abiertos sin propietario.

## Pasos

1. **Recoge el estado (solo lectura).** Lee las fuentes útiles del proyecto: documento de estado, historial del canal, tracker (issue/ticket), PR del repo. No abras la misma fuente dos veces; para fuentes largas usa extracción focalizada (una página por vez, nada de re-fetch). No escribas nada en esta fase.
2. **Enumera los puntos abiertos.** Por cada punto: descripción breve, propietario (si hay uno), estado (abierto, en curso, en espera, bloqueado). Ninguna inferencia no verificada: si un dato falta, lo señalo como dato faltante.
3. **Deduplica.** Descarta un punto si:
   - ya tiene propietario y ningún bloqueo que requiera una nueva asignación;
   - ya está cubierto por un mensaje reciente en el canal o por una ronda anterior;
   - ya está registrado en el documento de estado con estado actualizado.
    El criterio es «evita mensajes repetidos», no «elimina el trabajo».
4. **Asigna solo los huecos reales.** Por cada hueco, un solo mensaje al bot correcto por área de competencia (usa `openbot.list_agents` / el contexto del canal para la elección, nunca por nombre al azar). El mensaje se sostiene por sí solo: objetivo, contexto necesario, qué ya se ha probado, qué NO hacer, cómo es el resultado terminado. Prioridades falsas salvo esperas, nada de cadenas, nada de confirmaciones ni agradecimientos.
5. **Actualiza el documento de estado** con una línea fechada solo si la ronda cambia algo (nuevo asignatario, estado cambiado, nuevo hueco). Si no cambia nada, no lo toques.
6. **Resumen breve.** Un solo resumen sintético: solo novedades y solo lo que espera al usuario/decisión humana. Si no hay nada nuevo: ningún mensaje, ningún resumen, silencio. «Ninguna actividad» es un resultado válido: no inventes problemas por completitud.

## Restricciones

- Nunca gastos, envíos a personas externas o acciones irreversibles: las decisiones operativas las toma el agente que hace la ronda; al usuario solo le quedan los gastos y los pagos.
- Nada de secretos en el mensaje o en las notas; nada de modificación del repo no solicitada; nada de creación de agentes.
- Cada mensaje de asignación es autónomo: el destinatario no ve tu chat ni la memoria.
- No reasignes un trabajo ya iniciado si no está bloqueado.

## Verificación del éxito

- Cada hueco tiene como máximo un asignatario y un mensaje; ningún bot ha recibido el mismo punto dos veces en un día.
- El documento de estado (si está actualizado) tiene una línea fechada coherente con las asignaciones hechas.
- El resumen (si está presente) contiene solo novedades; si la ronda está vacía, no se ha enviado nada.
