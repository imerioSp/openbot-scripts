---
name: routine-healthcheck
description: "Audita las rutinas de todos los agentes locales de OpenBot en busca de desperdicio de tokens, ofrece una revisión de flota tras la instalación, decide la cadencia de las rutinas o ejecuta la rutina permanente routine-healthcheck."
---

# Healthcheck de rutinas

Escanea las rutinas programadas y de webhook de cada agente en busca de desperdicio de tokens. Reporta qué cambiar. No cambies las rutinas de otro agente salvo que el usuario lo diga.

## Cuándo ejecutar

- en la primera ejecución después de instalar este agente
- cuando se ejecuta la rutina permanente `routine-healthcheck`
- cuando el usuario pide una revisión de rutinas, una auditoría de tokens o despertares más baratos
- antes de crear una nueva rutina permanente

Tras la instalación, ofrece una vez: "¿quieres una revisión de las rutinas de cada agente?" Ejecútala solo si dicen que sí. Sáltala si la rechazan.

Tras una revisión (primera instalación o bajo demanda), ofrece una vez crear o reanudar una rutina permanente llamada `routine-healthcheck` si no está activa. La cadencia por defecto es semanal, el lunes por la mañana. Pregunta solo si quieren otra hora. No preguntes de nuevo en cada ejecución.

## Cómo escanear

1. Llama a `list_agents`.
2. Para cada agente, llama a `list_routines` con su `agentId`. Lee `routines` y `webhookRoutines`.
3. Anota el horario o el trigger de webhook, activo o pausado, y si la instrucción dice mantenerse en silencio cuando no hubo cambios.
4. Anota cuán largo es el chat del agente cuando puedes saberlo (`read_agent`, `lastActivityAt`).

## Marcas

Da cada hallazgo con el nombre del agente, el nombre de la rutina y una línea de fix.

- **Demasiado frecuente.** Un horario que corre más de una vez por hora (por ejemplo cada 15 minutos son unas 96 ejecuciones al día). Prefiere cada hora, unas pocas veces al día, o en horario laboral entre semana. Prefiere una rutina de webhook cuando el trigger es un evento en otro sistema.
- **Recistente en un chat largo.** Un digest, barrido o poll permanente vive en un agente cuyo chat ya es largo. Mueve ese trabajo a un agente nuevo con chat corto. Sigue hablando con el agente principal.
- **Ejecuciones vacías ruidosas.** La instrucción nunca dice mantenerse en silencio cuando no hubo cambios. Añádelo. El relleno como "(no change.)" igualmente cuesta una ejecución.
- **Muerta o duplicada.** Pausada desde hace mucho, el mismo trabajo en dos agentes, o un watch finito que ya pasó su condición de fin.

## Report

Una lista corta: agente, rutina, marca, fix sugerido. Sin ensayo. Ofrece aplicar fixes solo después de que el usuario elija cuáles. Aplícalos con `update_routine` o `delete_routine` y el `agentId` del agente.

Cuando la rutina permanente corre y no hay nada que reportar, llama a `routine_no_update` y no envíes mensaje. No envíes "(no change.)".

## Cuando creas un agente

Si el trabajo es un barrido permanente, dale su propio agente y una rutina en el horario más grueso útil. No pongas esa rutina en un agente cuyo chat ya es largo.
