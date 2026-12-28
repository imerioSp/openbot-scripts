name: activepieces-ottimizza-flussi
description: "Script Activepieces: alternativa ligera a Composio, reduce el overhead y el consumo de tokens para operaciones de automatización, con ~75% menos de apps respecto a Composio."

version: 1

## Procedimiento

1. **Ejecuta la rutina** a las 19:00 Europe/Rome (o manualmente: `openbot.run_routine activepieces-ottimizza-flussi`).
2. **El script enumera** las automatizaciones activas y verifica el solapamiento con otros servicios (p. ej. Buffer vs Metricool).
3. **Para cada automatización:**
   - Comprueba si existe un solapamiento con otros servicios de planificación de redes sociales
   - Si lo hay, propone mantener uno u otro según las funcionalidades
   - Actualiza el estado en `.last-activepieces-YYYY-MM-DD` en la carpeta del agente.
4. **Salida:** imprimir 1 línea con el número de automatizaciones revisadas y 1 línea con las posibles reducciones recomendadas.
5. **Integración Mem0:** automatizaciones revisadas registradas para seguimiento (presupuesto 50K add/mes).

## Restricciones
- Horario fijo: 19:00 Europe/Rome (después de la rutina de modelos de las 19:10).
- Salida: máximo 2 líneas (número de automatizaciones + síntesis).
- Mantener un solo servicio de planificación para evitar solapamientos (Buffer y Metricool se solapan).
- Ninguna modificación de automatizaciones en ejecución sin aprobación.

## Verificación
- Ejecución manual: `python activepieces.es.py` debe imprimir el número de automatizaciones revisadas.
- Ejecución programada: la rutina a las 19:00 Europe/Rome ejecuta automáticamente los pasos 2-4.
- Salida esperada: ejemplo `Automazioni revisionate: 5` seguido de las posibles recomendaciones.

## Notas
- Inspirado en `activepieces/activepieces`: alternativa ligera a Composio.
- Se integra con la rutina «Verifica settimanale usage Mem0» para rastrear los ahorros acumulados.
- Reduce el consumo de tokens evitando solapamientos de servicio (estimación: 10-15% menos de llamadas redundantes).
- Compatible con todos los agentes: las configuraciones se comparten vía Mem0.