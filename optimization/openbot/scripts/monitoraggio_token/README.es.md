name: monitoraggio-consumi-token-giornaliero
description: "Script para el monitoreo diario del consumo de tokens: ejecuta la rutina de resumen a las 21:00 Europe/Rome, guarda el output en Mem0 con budget tracking, output breve para Telegram. Reutiliza los datos ya en memoria (presupuesto 50K add/mes, ~23% usado)."
version: 1

## Procedimiento

1. **Ejecuta la rutina** a las 21:00 Europe/Rome (o manualmente: `openbot.run_routine monitoraggio-consumi-token-giornaliero`).
2. **Consulta openbot.db** (tabla agent_usage_records) para el día anterior 00:00-24:00.
3. **Calcula totales**: input, output, costo_usd, costo_eur por bot y modelo.
4. **Guarda en Mem0** con `add_memory({text: "Riassunto token GiornoX: totale N token, M bot, costo $0.00 EUR 0.00", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.
5. **Output breve**: imprimir solo 2-3 líneas esenciales (total de tokens, coste, posibles excesos).
6. **No inventes datos**: si openbot.db está vacío, señala «Nessun dato disponibile per oggi».

## Restricciones
- Horario fijo: 21:00 Europe/Rome (después del run de las 00:25, los datos del día anterior están escritos).
- Presupuesto mensual Mem0: 50K add/mes ~23% usado (no superar).
- Output: máximo 3 líneas, ninguna tabla compleja.
- Claves/secretos nunca en el chat: usar Vault o variables de entorno (.env).
- Idempotencia: si ya se ejecutó hoy, no repetir (comprobar la fecha del run anterior).

## Verificación
- Ejecución manual: `python monitoraggio_token.es.py` debe imprimir 2-3 líneas esenciales.
- Ejecución programada: la rutina a las 21:00 Europe/Rome ejecuta automáticamente los pasos 2-5.
- Output esperado: `Totale token: ~XXX (input+output). Costo: $0.00 EUR 0.00. Giorno: YYYY-MM-DD.`