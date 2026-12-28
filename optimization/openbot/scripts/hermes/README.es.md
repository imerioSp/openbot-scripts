name: hermes-extraction-patterns
description: "Script hermes para skills/triggers/output de extracción de patrones: extrae patrones recurrentes de prompts/instrucciones de agentes, reduce repeticiones y mejora la calidad del output."

version: 1

## Procedimiento

1. **Ejecuta la rutina** a las 18:45 Europe/Rome (o manualmente: `openbot.run_routine hermes-extraction-patterns`).
2. **El script analiza** los prompts y las instrucciones de los agentes para detectar patrones recurrentes.
3. **Para cada prompt/instrucción:**
   - Identifica patrones estructurales (formato, tono, estructura solicitada)
   - Elimina repeticiones no esenciales
   - Sugiere optimizaciones para reducir tokens manteniendo la calidad
4. **Guardado:** patrones extraídos guardados en `shared/openbot-scripts/hermes/extracted-patterns.json`.
5. **Salida:** imprimir 1 línea con el número de patrones extraídos y 1 línea con las posibles sugerencias de optimización.
6. **Integración Mem0:** patrones extraídos registrados para seguimiento (presupuesto 50K add/mes).

## Restricciones
- Horario fijo: 18:45 Europe/Rome (antes de la rutina de modelos de las 19:00).
- Cada patrón debe tener una etiqueta identificativa única.
- Las optimizaciones se sugieren pero no se imponen: la decisión final corresponde al usuario.
- Coste: 1 llamada API por batch de prompts (mínimo), modo batch disponible para >10 prompts.
- Formato de salida JSON: label, description, token_risparmio_stimato.

## Verificación
- Ejecución manual: `python skills-patterns.es.py` debe imprimir «Pattern estratti: N» y «Suggerimenti: M».
- Ejecución programada: la rutina a las 18:45 Europe/Rome ejecuta automáticamente los pasos 2-5.
- Salida esperada: ejemplo `Pattern estratti: 8, Suggerimenti: 3` seguido de la ruta del archivo JSON.

## Notas
- Inspirado en `hermes/skills-patterns`: extracción de patrones para agentes italianos.
- Se integra con la rutina «Verifica settimanale usage Mem0» para rastrear los extraídos.
- Reduce el consumo de tokens eliminando repeticiones innecesarias (estimación: 10-15% menos para prompts largos).
- Compatible con todos los agentes: los patrones son configurables para cada agente.
- Reutilizable: los mismos patrones pueden aplicarse a prompts similares en el futuro.