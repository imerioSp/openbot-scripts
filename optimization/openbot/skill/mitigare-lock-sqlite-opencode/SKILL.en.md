---
name: Mitigate OpenCode SQLite locks
description: Mitigates OpenCode "database is locked" errors by limiting turn concurrency instead of modifying the binary. Use it when the log shows recurring SQLite locks with multiple agents in parallel.
---

# Mitigate OpenCode SQLite locks

## Procedure

1. **Measure before acting.** Count the `database is locked` errors in the log (`/data/.local/share/opencode/log/opencode.log`) and check disk space with `df -h /data`: if the disk is nearly full, free space before anything else, because a full disk generates locks even with little concurrency.
2. **Check the busy_timeout.** Search the runtime with `grep "OPENCODE_DB_BUSY_TIMEOUT_MS" app.asar` (or in the equivalent path of the installation).
3. **Do not patch the binary** if the timeout is a compiled constant (100 ms): the patch is lost at every update and is not a durable solution.
4. **Back up** the configuration before modifying it: copy `/data/.config/OpenBot/openbot-host-turn-limits-v1.json` to a `.bak` file.
5. **Limit the concurrency** in the JSON, keeping `limitPolicy` on `wait` so excess requests stay queued instead of failing:
   ```json
   {"version":1,"turnLimit":6,"agentTaskLimit":2}
   ```
   `turnLimit` cuts peaks of simultaneous turns; `agentTaskLimit` prevents a single agent from monopolizing the slots. If the number of agents or the load changes, adapt the values keeping a ratio of about 3:1 between the server limit and the per-agent limit.
   Validate the file before applying it with `jq . <file> > /dev/null`: a broken JSON prevents startup.
6. **Verify that OpenBot is active** and has read the new configuration (processes running, valid JSON).
7. **Recount the errors** in the log after the change and compare them with the initial count. A short observation window is not enough: re-check after at least 24 hours before declaring the problem solved.

## Rules

- Do not modify the binary to change the timeout: the change does not survive updates.
- Do not edit the configuration without a backup.
- Prefer reducing concurrency rather than touching the database.
- The automatic restart/update when OpenBot is idle (`scripts/watch-idle-update.sh`) is a separate intervention: check it only if requested, do not confuse it with the lock mitigation.
- If the errors continue after the mitigation, check disk and number of agents in parallel again before lowering the limits further.

## Expected result

A short report in English: configuration applied (values of `turnLimit` and `agentTaskLimit`), error count before and after, process status, and the warning that the verification must be repeated within the following 24 hours. If the timeout cannot be changed, say so explicitly instead of attempting a patch.