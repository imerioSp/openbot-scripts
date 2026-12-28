---
name: OpenBot turn concurrency limits
description: "Mitigate OpenBot «database is locked» errors by reducing
  parallel turns in openbot-host-turn-limits-v1.json, with backup and verification.
  Use it when multiple agents run together and the logs show locks or lost turns:
  busy_timeout cannot be raised, the concurrency limit is the solution."
---

## Procedure

1. **Measure the symptom.** Search «database is locked» in the host logs and count the agents active in parallel: you need them to justify the chosen value and for comparison after the change.
2. **Check disk space first.** If it is nearly exhausted, report it immediately: it worsens the locks and may be the real cause.
3. **Do not patch the runtime to raise busy_timeout.** It is a fixed constant (100 ms in the OpenCode runtime), with no variable or setting, so the change is lost at every update. Do not touch the binary.
4. **Ask for the ok before modifying the installation** and explain in one line what you will do. Without ok, stop at the diagnosis.
5. **Read the configuration.** Open `openbot-host-turn-limits-v1.json` in the OpenBot host configuration and note the current values for parallel turns (global and per agent).
6. **Make a backup right away:** `cp openbot-host-turn-limits-v1.json openbot-host-turn-limits-v1.json.bak`. It is needed to restore if the service no longer starts.
7. **Set the limits:** at most 6 turns in parallel on the server and 2 per agent. Reason: with many simultaneous agents the peaks generate hundreds of locks; 6 cuts them without stopping the routines, which at most wait in queue. If the number of agents or the load changes, adapt the values keeping a ratio of about 3:1 between the server limit and the per-agent limit.
8. **Validate the file before applying it:** `jq . openbot-host-turn-limits-v1.json > /dev/null`. A broken JSON prevents startup.
9. **Restart or reload OpenBot** if the configuration is read at startup, then verify that the processes are active with `pgrep`/`ps`.
10. **Check the logs after the change:** no new «database is locked» errors should appear.
11. **Recheck after 24 hours.** If the locks return, propose a runtime patch or an upstream update with lock retry; do not raise busy_timeout by hand.
12. **Automatic restart when idle (if requested separately):** verify `scripts/watch-idle-update.sh`; it must wait for two consecutive checks at zero turns, update via HomeCloud and shut down after 24 hours or if there is nothing to install. It is a separate intervention from the concurrency limits: do not confuse them.

## How it wants the result

Answer in Italian, briefly. For each item indicate the state (done or blocked) and what is needed from the user. If you changed a file, write the name, values before → after and where the backup is. If an intervention requires payments or is irreversible, stop and ask. Do not paste keys, tokens or secrets in the answer.

## Verification

- `jq . openbot-host-turn-limits-v1.json` completes without errors.
- The OpenBot processes are active.
- No new «database is locked» in the logs right after the change and after 24 hours.
- The backup is present and restorable.
- If requested, the inactivity watcher is active and confirmed in the log.
