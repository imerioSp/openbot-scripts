name: openclaw-route-messages
description: "Script para el routing de intenciones de mensajes de chat: detecta la intención y desvía al handler apropiado, reduciendo llamadas API erróneas y consumo de tokens."

version: 1

## Procedimiento

1. **Ejecuta la rutina** a las 19:00 Europe/Rome (o manualmente: `openbot.run_routine openclaw-route-messages`).
2. **El script analiza** el mensaje entrante usando un mapping de palabras clave para 5 intenciones principales:
   - `token_analysis`: reportes de consumo, costes, modelos
   - `triage_jira`: issues de Jira, asignaciones, workflow
   - `prompt_optimization`: prompts, tokens, compresión
   - `qa_test`: tests, capturas de pantalla, verificaciones
   - `social_post`: publicaciones sociales, posts
3. **Para cada mensaje:**
   - Se detecta la intención con un puntuaje de palabras clave
   - Se desvía al handler designado (p. ej. OptimizerBot para tokens, BackendBot para Jira)
   - Salida: 1 línea JSON con intent, handler, action
4. **Guardado:** los resultados se guardan en `.last-openclaw-YYYY-MM-DD` en la carpeta del agente.
5. **Integración Mem0:** las intenciones detectadas se registran para tracking (presupuesto 50K add/mes).

## Restricciones
- Horario fijo: 19:00 Europe/Rome (después de la rutina de modelos de las 19:10).
- Salida: 1 línea JSON por mensaje procesado.
- Mapping de palabras clave: 5 intenciones principales + default.
- Ninguna modificación de mensajes cerrados o en review sin aprobación.
- Herramientas esenciales: solo detección de palabras clave, ninguna llamada API externa en este script.

## Verificación
- Run manual: `python openclaw.es.py` debe imprimir una salida JSON para cada mensaje de ejemplo.
- Run programado: la rutina a las 19:00 Europe/Rome ejecuta automáticamente los pasos 2-4.
- Salida esperada: ejemplo `{"intent": "token_analysis", "handler": "OptimizerBot", "action": "Route to OptimizerBot for token analysis"}`.

## Notas
- Inspirado en `openclaw/openclaw`: routing ligero para mensajes de chat.
- Se integra con la rutina "Verificación semanal de uso de Mem0" para rastrear los routings realizados.
- Reduce el consumo de tokens evitando handlers equivocados (estimación: 15-20% menos llamadas erróneas).
- Compatible con todos los agentes: los handlers son configurables para cada agente.