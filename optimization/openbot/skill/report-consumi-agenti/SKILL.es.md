---
name: report-consumi-agenti
description: "Úsala cuando el usuario u Orchestrator preguntan cuántos tokens y créditos han consumido los agentes (hoy, ayer, por bot o por modelo), una comparación entre días o cuán fiable es un modelo. Lee la base de datos local de OpenBot con un script Python y devuelve una tabla sintética con un índice de fiabilidad por modelo."
---

# Informe de consumos de agentes

Objetivo: dar números reales sobre los consumos, sin inventarlos y sin abrir el navegador.

## Fuente de los datos
- DB local: Linux `/data/.config/OpenBot/openbot.db` (o `~/.config/OpenBot/openbot.db`); Windows `%APPDATA%\OpenBot\openbot.db`. Tabla `agent_usage_records` (solo lectura). Override: variable `OPENBOT_DB`.
- Columnas: `agent_id`, `provider`, `model`, `occurred_at` (UTC), `tokens_json`, `estimated_cost_usd`, `rate_basis`.
- `tokens_json` claves: `uncachedInput`, `cachedInput`, `cacheCreation`, `output` (total = suma de las cuatro).
- Fiabilidad: también `projection_turns` (estado de los turnos) y `agent_usage_activity` (modelo por turno).
- Ningún tool OpenBot expone estos números: usa siempre estas tablas.

## Pasos
1. Ejecuta `python3 scripts/usage_report.es.py` (en Windows: `py`). Imprime totales de hoy y de ayer (zona Europe/Rome), por bot y por modelo, y al final la fiabilidad de los modelos.
2. Periodo distinto: pasa las fechas `YYYY-MM-DD YYYY-MM-DD`.
3. Convierte `agent_id` en nombres legibles con `openbot.list_agents`.
4. Señala siempre: los tokens incluyen el input en cache; los costes son 0 cuando los modelos son gratuitos.

## Fiabilidad de los modelos (índice IA)
Medida sobre los últimos 30 días (variable `RELIABILITY_DAYS` para cambiar la ventana), por modelo:

- **Llamadas vacías**: registro de consumo con 0 tokens, es decir llamadas sin respuesta útil. Tasa = vacías / llamadas.
- **Turnos fallidos**: turnos con estado `failed` atribuidos al modelo activo en la última actividad del turno. Tasa = fallidos / turnos. Los turnos `interrupted` (parados por la persona) no cuentan.
- **Abandonos**: turnos en los que el modelo fue sustituido por otro modelo (fallback). Tasa = abandonos / turnos.

Fórmula: `IA = 100 - %llamadas vacías - %turnos fallidos - 0.5 x %abandonos`, limitada a 0-100.

- **ALTA**: IA >= 90, **MEDIA**: 70-89, **BAJA**: < 70.
- Por debajo de 10 muestras (llamadas + turnos) el modelo es "datos insuficientes": ningún juicio.
- Un turno con varios modelos cuenta para cada uno; el fallido va solo al último.
- Es un proxy: un turno fallido puede depender también de errores de herramientas o del contexto, no solo del modelo. Con pocas muestras el índice es ruidoso.

## Restricciones
- Ninguna escritura en la base de datos (solo SELECT).
- Un solo mensaje al usuario, tabla breve (máx. 10 filas), en italiano.
- No releeas chat ni transcript: los números salen de la base de datos.
- Si falta el DB o el script, repórtalo con la ruta esperada y para (no inventes números).
