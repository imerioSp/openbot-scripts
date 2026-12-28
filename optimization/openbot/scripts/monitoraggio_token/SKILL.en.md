name: monitoraggio-consumi-token-giornaliero
description: "Script for daily token consumption monitoring: executes summary routine at 21:00 Europe/Rome, saves output to Mem0 with budget tracking, short output for Telegram. Reuses data already in memory (budget 50K adds/month, ~23% used)."
version: 1

## Procedure

1. **Run the routine** at 21:00 Europe/Rome (or manually: `openbot.run_routine monitoraggio-consumi-token-giornaliero`).
2. **Query openbot.db** (table agent_usage_records) for previous day 00:00-24:00.
3. **Calculate totals**: input, output, costo_usd, costo_eur per bot and model.
4. **Save to Mem0** with `add_memory({text: "Riassunto token GiornoX: totale N token, M bot, costo $0.00 EUR 0.00", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.
5. **Short output:** print only 2-3 essential lines (total tokens, cost, any overruns).
6. **Do not invent data:** if openbot.db is empty, report "Nessun dato disponibile per oggi".

## Constraints
- Fixed time: 21:00 Europe/Rome (after 00:25 run, previous day data is written).
- Monthly Mem0 budget: 50K adds/month ~23% used (do not exceed).
- Output: max 3 lines, no complex tables.
- Keys/secrets never in chat: use Vault or environment variables (.env).
- Idempotency: if already run today, do not repeat (check previous run date).

## Verification
- Manual run: `python monitoraggio_token.py` must print 2-3 essential lines.
- Scheduled run: routine at 21:00 Europe/Rome executes steps 2-5 automatically.
- Expected output: `Totale token: ~XXX (input+output). Costo: $0.00 EUR 0.00. Giorno: YYYY-MM-DD.`
