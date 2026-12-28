---
name: Agent usage report
description: "Use it when the user or Orchestrator ask how many tokens and credits agents have consumed (today, yesterday, per bot or per model), a comparison between days, or how reliable a model is. Reads the local OpenBot database with a Python script and returns a concise table with a reliability index per model."
---

# Agent usage report

Goal: give real numbers on usage, without inventing them and without opening the browser.

## Data source
- Local DB: Linux `/data/.config/OpenBot/openbot.db` (or `~/.config/OpenBot/openbot.db`); Windows `%APPDATA%\OpenBot\openbot.db`. Table `agent_usage_records` (read-only). Override: variable `OPENBOT_DB`.
- Columns: `agent_id`, `provider`, `model`, `occurred_at` (UTC), `tokens_json`, `estimated_cost_usd`, `rate_basis`.
- `tokens_json` keys: `uncachedInput`, `cachedInput`, `cacheCreation`, `output` (total = sum of the four).
- Reliability: also `projection_turns` (turn state) and `agent_usage_activity` (model per turn).
- No OpenBot tool exposes these numbers: always use these tables.

## Steps
1. Run `python3 scripts/usage_report.en.py` (on Windows: `py`). Prints today's and yesterday's totals (Europe/Rome timezone), per bot and per model, and at the bottom the model reliability.
2. Different period: pass dates `YYYY-MM-DD YYYY-MM-DD`.
3. Convert `agent_id` to readable names with `openbot.list_agents`.
4. Always note: tokens include cached input; costs are 0 when models are free.

## Model reliability (AI index)
Measured over the last 30 days (variable `RELIABILITY_DAYS` to change the window), per model:

- **Empty calls**: usage records with 0 tokens, i.e., calls without a useful response. Rate = empty / calls.
- **Failed turns**: turns with state `failed` attributed to the model active at the turn's last activity. Rate = failed / turns. `interrupted` turns (stopped by a person) do not count.
- **Abandonments**: turns where the model was replaced by another model (fallback). Rate = abandonments / turns.

Formula: `IA = 100 - %empty calls - %failed turns - 0.5 x %abandonments`, clamped to 0-100.

- **HIGH**: IA >= 90, **MEDIUM**: 70-89, **LOW**: < 70.
- Below 10 samples (calls + turns) the model is "insufficient data": no judgment.
- A turn with multiple models counts for each; the failed one goes only to the last.
- It is a proxy: a failed turn may also depend on tool errors or context, not just the model. With few samples the index is noisy.

## Constraints
- No writes to the database (SELECT only).
- A single message to the user, short table (max 10 rows), in Italian.
- Do not re-read chats or transcripts: numbers come from the database.
- If the DB or script is missing, report it with the expected path and stop (do not invent numbers).