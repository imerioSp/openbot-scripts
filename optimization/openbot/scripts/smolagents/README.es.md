name: smolagents-ottimizza-prompt
description: "Script para optimizar prompts usando un toolset esencial (smolagents): reduce tokens y coste manteniendo la calidad. Reutiliza la lógica de compresión de hermes-agent."

version: 1

## Procedimiento

1. **Ejecuta la rutina** a las 18:30 Europe/Rome (o manualmente: `openbot.run_routine smolagents-ottimizza-prompt`).
2. **Introduce el prompt** a optimizar (o pasa un archivo .prompt como argumento).
3. **El script elimina:**
   - Líneas duplicadas y placeholders excesivos
   - Instrucciones no esenciales
   - Reduce a 1-2 ejemplos representativos en lugar de muchos
4. **Establece un límite máximo de tokens** (default 2000, ajustable).
5. **Salida:** imprimir 1 línea con el prompt optimizado y 1 línea con el ahorro de tokens.
6. **Guarda** la versión optimizada en `.last-smolagents-YYYY-MM-DD` en la carpeta del agente.

## Restricciones
- Horario fijo: 18:30 Europe/Rome (antes de la rutina de modelos de las 19:00).
- Salida: máximo 2 líneas (prompt optimizado + meta).
- Reducción de tokens esperada: mínimo 10%, objetivo 30% para prompts largos.
- Ninguna eliminación de instrucciones críticas para la tarea (p. ej. reglas WCAG, formatos requeridos).
- Solo herramientas esenciales: db_query, token_count, format_output.

## Verificación
- Run manual: `python smolagents.es.py` debe imprimir el prompt optimizado y el ahorro de tokens.
- Run programado: la rutina a las 18:30 Europe/Rome ejecuta automáticamente los pasos 2-5.
- Salida esperada: ejemplo `Risparmio: 150 token (25% riduzione)` seguido del prompt comprimido.

## Notas
- Inspirado en `huggingface/smolagents`: framework ligero para agentes con herramientas mínimas.
- Se integra con la rutina "Verificación semanal de uso de Mem0" para rastrear los ahorros acumulados.
- Compatible con todos los agentes: el ahorro se acumula en Mem0.