name: n8n-workflow-ottimizzazione
description: "Script n8n para optimización de workflow: reduce nodos redundantes y consumo de tokens en las cadenas de automatización, con dry-run mode para probar los cambios antes de aplicarlos."

version: 1

## Procedimiento

1. **Ejecuta la rutina** a las 19:10 Europe/Rome (o manualmente: `openbot.run_routine n8n-workflow-ottimizzazione`).
2. **El script carga** los workflows n8n desde la carpeta `n8n/` y analiza la estructura de los nodos.
3. **Para cada workflow:**
   - Identifica nodos duplicados o redundantes (mismas funciones, salidas idénticas)
   - Verifica rutas de fallback innecesarias
   - Sugiere agrupaciones de nodos relacionados
4. **Salida en dry-run:** imprime el cambio propuesto sin aplicarlo (usa el flag `--dry-run`).
5. **Salida final:** imprimir 1 línea con el número de nodos analizados y 1 línea con el número de nodos sugeridos para eliminación/agrupación.
6. **Integración Mem0:** los workflows optimizados se registran para tracking (presupuesto 50K add/mes).

## Restricciones
- Horario fijo: 19:10 Europe/Rome (después de la rutina de modelos de las 19:00, antes de langgraph 19:15).
- Salida: máximo 2 líneas (número de nodos analizados + sugeridos).
- Modo dry-run obligatorio para la primera ejecución: verificar los cambios antes de aplicarlos.
- Ninguna eliminación de nodos críticos para la tarea (p. ej. nodos de disparo o finales).
- Herramientas esenciales: solo reorganización lógica, ninguna llamada API externa en este script.

## Verificación
- Run manual: `python3 n8n/token-report-workflow.json` (o script equivalente) debe imprimir el análisis de nodos.
- Run programado: la rutina a las 19:10 Europe/Rome ejecuta automáticamente los pasos 2-5.
- Salida esperada: ejemplo `Nodos analizados: 24, Sugeridos para eliminación: 6, Sugeridos para agrupación: 4`.

## Notas
- Inspirado en `n8n/token-report-workflow.json`: workflow para reportes de tokens y automatizaciones.
- Se integra con la rutina "Verificación semanal de uso de Mem0" para rastrear las optimizaciones.
- Reduce el consumo de tokens evitando nodos redundantes (estimación: 15-20% menos llamadas erróneas).
- Compatible con todos los agentes: los workflows son configurables para cada agente.
- Siempre usar `--dry-run` en el primer run para verificar los cambios propuestos.

## Advertencias
- Los archivos JSON n8n contienen configuraciones complejas: hacer backup antes de cambios automáticos.
- Los cambios propuestos por el script deben verificarse manualmente antes de aplicarse al workflow activo.
- En caso de duda, conservar la configuración original y solicitar revisión a @Orchestratore.