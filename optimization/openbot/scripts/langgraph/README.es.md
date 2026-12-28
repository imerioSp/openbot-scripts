name: langgraph-ridisegno-chain
description: "Script langgraph para el rediseño de cadenas de agentes en grafo con retries limitados: reduce llamadas API redundantes y consumo de tokens reorganizando los modelos en grafos direccionales acíclicos."

version: 1

## Procedimiento

1. **Ejecuta la rutina** a las 19:15 Europe/Rome (o manualmente: `openbot.run_routine langgraph-ridisegno-chain`).
2. **El script carga** las cadenas de agentes desde los archivos de respaldo/configuración existentes.
3. **Para cada cadena:**
   - Extrae nodos únicos con los modelos correspondientes
   - Crea edges de fallback y retries limitados entre los modelos
   - Ordena los modelos free-tier antes de los de pago
   - Elimina nodos duplicados o cadenas largas innecesarias
4. **Salida:** imprimir 1 línea con el número de cadenas rediseñadas y 1 línea con el gráfico resultante en formato legible.
5. **Guardado:** resultados guardados en `.last-langgraph-YYYY-MM-DD` en la carpeta del agente.
6. **Integración Mem0:** grafos rediseñados registrados para seguimiento (presupuesto 50K add/mes).

## Restricciones

- Horario fijo: 19:15 Europe/Rome (después de la rutina de modelos de las 19:00).
- Salida: máximo 2 líneas (número de cadenas + síntesis del gráfico).
- Prioridad free-tier: los modelos gratuitos deben aparecer antes que los de pago.
- Ninguna eliminación de modelos críticos para la tarea (p. ej. los modelos principales por calidad).
- Herramientas esenciales: solo reorganización lógica, ninguna llamada API externa en este script.

## Verificación

- Ejecución manual: `python chain-redesign.es.py` debe imprimir el número de cadenas analizadas y el gráfico resultante.
- Ejecución programada: la rutina a las 19:15 Europe/Rome ejecuta automáticamente los pasos 2-4.
- Salida esperada: ejemplo `Catene ridisegnate: 36` seguido de la síntesis de los nuevos grafos.

## Notas

- Inspirado en `langchain-ai/langgraph`: framework para grafos de agentes con retries limitados.
- Se integra con la rutina «Verifica settimanale usage Mem0» para rastrear los rediseños realizados.
- Reduce el consumo de tokens evitando llamadas de modelo redundantes (estimación: 20-25% menos).
- Compatible con todos los agentes: los grafos son configurables para cada agente.
- Los graph resultantes pueden aplicarse actualizando los archivos `catene-agenti*.json`.