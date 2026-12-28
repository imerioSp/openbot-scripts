---
name: "OpenCode database lock diagnosis"
description: "Diagnose a failed OpenCode turn with save error or lock on the local SQLite database, distinguishing write concurrency from a model error. Use when multiple agents in parallel produce lost turns, blocks or abnormal closures."
---

# OpenCode database lock diagnosis

## Procedure

1. **Recognize the symptom**: turn not saved in OpenCode storage or database locked message. Rule: treat as SQLite concurrency, not model error, because the turn executed and only the write failed; do not retry with another model.
2. **Locate the database**: `/data/.local/share/opencode/opencode.db`. Rule: do not touch `/data/.config/OpenBot/openbot.db`, which holds agent usage and must be opened read-only (`mode=ro`).
3. **Inspect logs and size**: check file size (`ls -lh`, `du -h`), search lock occurrences in OpenCode log and count by time band. Rule: correlate peaks with running routines or loops, because lock lasts longer with long parallel turns.
4. **Do not run `opencode stats`** on this database: it is slow and keeps the server busy.
5. **Map concurrency**: active agents, parallel routines, MCP servers loaded per agent. Rule: each MCP adds kv rows written each turn.
6. **Reduce parallel writes** by impact:
   - move heavy routines to threads (`runIn: "thread"`) so each run starts from short context;
   - pause or delete loops that keep failing, especially those requiring human action;
   - trim unused MCPs per agent, keeping only those used by work;
   - lower the number of agents run in parallel.
7. **For a stuck or oversized database**: stop the OpenCode server, run `VACUUM` (and optional MCP schema cache cleanup), then restart. Rule: do it with server stopped, otherwise lock worsens; check free disk space too.
8. **Evaluate structural fixes**: retry with exponential backoff on lock timeouts, sharding by session or session tree, OpenCode update. Rule: installed version may not retry locks, so verify version and consider update.
9. **If another agent's turn is blocked**: do not repeat the same request; read steps and evidence already produced, complete the rest and ask only for the missing part.
10. **Verify after changes**: recheck log for new lock occurrences, compare failed turns and measure tokens per call of heavy agents.

## Result format
- Short Italian message (max ten lines): cause (SQLite lock), what already applied, what remains.
- Table for anomalous agents: agent | tokens per call | cause | action.
- Always distinguish model error from storage error and do not attribute blocks to prompts.
- For expenses, sends, access or irreversible actions prepare proposal and ask confirmation.

## Verification
- No new lock occurrences in log after changes.
- Fewer failed turns and fewer tokens per call on heavy agents.
- `opencode.db` stable in size and `openbot.db` intact, never modified.
" path="/data/OpenBot/Shared/openbot-scripts/optimization/openbot/skill/diagnosi-lock-database-opencode/SKILL.en.md