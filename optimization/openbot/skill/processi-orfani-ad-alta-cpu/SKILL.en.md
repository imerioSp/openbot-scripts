---
name: High-CPU orphan processes
description: Stops and prevents orphan processes that saturate the CPU, reconstructing their cause from session logs before declaring them unrecoverable. Use it when the CPU is at 100%, the load is high, or active loops remain after a test.
---

## Procedure

1. **Measure and identify the candidates.** Run `ps -eo pid,ppid,pcpu,etimes,cmd --sort=-pcpu | head -20` and `pgrep -af 'while True'`. A process with high CPU, PPID 1 (orphan adopted by init), and a loop command is suspicious.
   - Rule: an infinite loop does not terminate and produces no useful work, so do not wait for it to close on its own.

2. **Reconstruct the origin before declaring it unrecoverable.** Read the start time with `ps -o lstart= -p <pid>`, then search the command and that time in the OpenCode session logs (`/data/.config/OpenBot/logs`, session directory under `/tmp/opencode`), in the shell history, and in the OpenCode database. Compare the process count with `nproc`: more identical processes indicate a parallel test.
   - Rule: declare the command unrecoverable only after checking logs, history, and database, and report what you found and what is missing.

3. **Terminate in a targeted way.** Use `kill -TERM <pid>` and, if the process is still alive after a few seconds, `kill -KILL <pid>`.
   - Rule: do not use `kill %N`, because in non-interactive shells (`bash -c`) job control does not exist and the kill fails.
   - Rule: do not terminate processes you have not identified as orphan loops.

4. **Prevent in tests.** Launch every test with long-running processes under `timeout`, for example `timeout 20 python3 -c 'while True: pass'`; alternatively save the PIDs from `$!` in an array and close them with a trap at the end.
   - Rule: do not hide the closing error with `2>/dev/null`, otherwise the loops stay orphaned silently; always check the exit code.

5. **Verify the cleanup.** Run `pgrep -af <pattern>` and check that the closed PIDs no longer appear; re-check `ps` and the load.
   - Rule: always verify after closing, because a failed kill produces no visible error.

6. **Automate only the certain cases.** In `scripts/cleanup-tmp.sh` filter with `ps -eo pid=,ppid=,pcpu=,etimes=,cmd=`, select only the exact orphan loops (PPID 1) above 80% CPU for over an hour and kill them; report everything else with PID and command, asking for confirmation.
   - Rule: a broad filter risks killing legitimate processes.

7. **Make the rule permanent.** Add to `AGENTS.md` the obligation to use `timeout` or the PIDs from `$!`, and the ban on `kill %N` in non-interactive shells.

## How it wants the result

Write in English, concisely: first a line about what you are about to change, then what you did and found. Report whether it was a loop, the reconstructed origin, the prevention applied, and the verification. Do not touch data or files without need and do not share keys or secrets.

## Verification

- `pgrep -af` no longer shows the closed loops and no other process was touched.
- Load and CPU are going down again.
- The automatic filter, tested with two real orphan loops, kills only those.