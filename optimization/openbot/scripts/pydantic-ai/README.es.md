name: pydantic-schema-prompt
description: "Script para esquemas typed (pydantic) de prompts y registros de uso: validación, documentación autogenerada, reducción de errores de formato. Se integra con Mem0 para el tracking del ahorro de tokens."

version: 1

## Procedimiento

1. **Ejecuta la rutina** a las 18:45 Europe/Rome (o manualmente: `openbot.run_routine pydantic-schema-prompt`).
2. **El script genera/actualiza** los esquemas typed para todos los prompts de los agentes (system + user template con {{input}}).
3. **Para cada prompt:**
   - Validación: comprobación de que `{{input}}` esté presente
   - Estimación aproximada de tokens (1 token ≈ 4 caracteres en italiano)
   - Tags automáticos según el contenido (italiano, conciso, wcag, etc.)
4. **Guardado:** todos los esquemas se guardan en `shared/openbot-scripts/pydantic-ai/prompt_schema.json`.
5. **Salida:** imprimir 1 línea con el número de prompts procesados y 1 línea con los posibles errores de validación.
6. **Integración Mem0:** los nuevos esquemas se registran en Mem0 con `add_memory({text: "Schema prompt nuovo: ID X, Y token stimati, tag Z", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.

## Restricciones
- Horario fijo: 18:45 Europe/Rome (antes de la rutina de modelos de las 19:00).
- Cada prompt debe tener `{{input}}` en el template user (obligatorio).
- Los tags se sugieren automáticamente pero son modificables por el usuario.
- Coste: 1 call API por prompt (mínimo), batch mode disponible para >5 prompts.
- Formato de salida JSON estricto: ningún campo opcional omitido sin motivo.

## Verificación
- Run manual: `python schemas.es.py` debe imprimir "Prompt salvati: N" y "Usage record valid: True/False".
- Run programado: la rutina a las 18:45 Europe/Rome ejecuta automáticamente los pasos 2-5.
- Salida esperada: ejemplo `Prompt processati: 8, Errori: 0` seguido de la ruta del archivo JSON.

## Notas
- Inspirado en `pydantic/pydantic-ai`: validación de datos type-safe para workflows LLM.
- Se integra con la rutina "Verificación semanal de uso de Mem0" para rastrear los esquemas actualizados.
- Compatible con todos los agentes: los esquemas se comparten vía Mem0.
- Reutilizable: los mismos esquemas pueden usarse para generar documentación automática.