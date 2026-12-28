name: agno-memory-integrazione
description: "Script agno para la integración de memoria persistente: gestiona la persistencia de memoria cross-turn y el registro del esquema de prompt en Mem0, reduciendo las pérdidas de contexto entre turnos."

version: 1

## Procedimiento

1. **Ejecuta la rutina** a las 18:30 Europe/Rome (o manualmente: `openbot.run_routine agno-memory-integrazione`).
2. **El script carga** las memorias activas desde Mem0 y verifica la coherencia cross-turn.
3. **Para cada memoria:**
   - Comprueba que `user_id` y `agent_id` estén presentes y sean coherentes
   - Estima los tokens aproximados (1 token ≈ 4 caracteres en italiano)
   - Etiquetas automáticas según el contenido (italiano, conciso, wcag, etc.)
4. **Guardado:** todos los esquemas guardados en `shared/openbot-scripts/agno/prompt_schema.json`.
5. **Salida:** imprimir 1 línea con el número de memorias procesadas y 1 línea con los posibles errores de validación.
6. **Integración Mem0:** nuevas memorias registradas con `add_memory({text: "Memoria agno ID X, Y token stimati, tag Z", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.

## Restricciones
- Horario fijo: 18:30 Europe/Rome (antes de la rutina de modelos de las 19:00).
- Cada memoria debe tener `user_id` y `agent_id` obligatorios.
- Las etiquetas se sugieren automáticamente pero son modificables por el usuario.
- Coste: 1 llamada API por memoria (mínimo), modo batch disponible para >5 memorias.
- Formato de salida JSON estricto: ningún campo opcional omitido sin motivo.

## Verificación
- Ejecución manual: `python agno-memory.es.py` debe imprimir «Memorie processate: N» y «Valid: True/False».
- Ejecución programada: la rutina a las 18:30 Europe/Rome ejecuta automáticamente los pasos 2-5.
- Salida esperada: ejemplo `Memorie processate: 12, Errori: 0` seguido de la ruta del archivo JSON.

## Notas
- Inspirado en `agno/agno-memory`: memoria persistente para agentes.
- Se integra con la rutina «Verifica settimanale usage Mem0» para rastrear las memorias actualizadas.
- Reduce el consumo de tokens evitando pérdidas de contexto entre turnos (estimación: 15-20% menos redundancias).
- Compatible con todos los agentes: las memorias se comparten vía Mem0.
- Reutilizable: los mismos esquemas pueden usarse para generar documentación automática.