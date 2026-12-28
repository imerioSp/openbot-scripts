---
name: Desbloqueo de agentes OpenBot
description: "Desbloquea agentes OpenBot parados por un error interno del servicio:
  verifica primero los errores locales con Configuratore, luego reporta a la
  plataforma y pide un reinicio al usuario, y por último reejecuta las tareas
  que quedaron pendientes. Úsala cuando un agente responde 'Internal service
  failure' o un turno falla por un error de servicio."
---

# Desbloquear agentes OpenBot por error interno del servicio

## Cuándo usarla
- Un agente está `blocked` con `Internal service failure`.
- Un turno falló por un error de almacenamiento o de servicio y la petición del usuario quedó sin respuesta.
- No usarla para errores de configuración local ya conocidos.

## Procedimiento
1. Anota las tareas pendientes: agentes bloqueados, turnos fallidos, peticiones de usuario sin respuesta.
2. Pide a Configuratore que verifique errores locales en el servidor. Espera la respuesta. No inspecciones logs ni repares el servicio por tu cuenta.
3. Si Configuratore encuentra errores locales, deja que los resuelva o indique el paso siguiente; no pidas el reinicio mientras la causa no esté clara.
4. Si no hay errores locales, comunica al usuario que es un error del servicio OpenBot. Pídele que reporte el problema al equipo de la plataforma y reinicie el servicio. Aporta el enlace https://github.com/openbot-hub/openbot/issues/new/choose y un informe con el error, los agentes implicados, la verificación de Configuratore y el timestamp.
5. Si el usuario lo pide, puedes además pedir soporte a Orchestratore para confirmar el bloqueo y las acciones posibles.
6. Tras el reinicio declarado por el usuario, envía mensajes de verificación a los agentes bloqueados. Espera una confirmación explícita; no des por desbloqueado sin respuesta.
7. Si un agente confirma que está desbloqueado, reejecuta de inmediato las tareas pendientes. Recoge los resultados y reporta cualquier acción manual o límite.
8. Si nadie responde, informa al usuario que el servicio puede no haber vuelto a estar en línea y espera confirmación o una nueva respuesta.
9. No repares el servicio ni los logs; no cambies las rutinas de otros agentes sin petición explícita.

## Verificación
- Cada agente previamente bloqueado ha respondido o ha ejecutado la tarea pendiente.
- Los resultados se reportan con evidencias y acciones manuales pendientes.
