---
name: Safe cleanup of old files
description: Frees space on a Linux server by safely removing folders and caches older than 5 days, and main Git checkouts already pushed and rebuildable. Use it when the disk is full or for a periodic cleanup of /tmp, worktrees, and caches, without touching files in use or unsaved data.
---

# Safe cleanup of old files

## Procedure

1. **Measure before touching anything.** Run `df -h` and note used/free space and percentage; then `du -sh <zone>` on the candidate zones. Without the initial measurement you cannot demonstrate how much you freed.
2. **List the candidate zones**, usually: `/tmp`, worktrees under `/tmp/opencode`, npm caches (`_cacache`, `_npx`), other package caches. Do not widen to other zones without reason.
3. **For each folder verify the conditions before deleting it.** If a single one is missing, skip it.
   - **Older than 5 days** (minimum threshold): check the modification date, e.g. `find <dir> -maxdepth 0 -mmin +7200`. A recently modified folder may still be active.
   - **Not open by processes**: use `lsof +D <dir>` or `fuser -m <dir>`. If some process keeps it open, skip it even if old.
   - **No unsaved Git changes**: if it is a worktree, `git -C <dir> status --porcelain`. If the output is not empty, skip it.
4. **Main Git checkouts: delete them even if younger than 5 days, provided they are already pushed to GitHub.** Verify all conditions: not in use, clean (`git status --porcelain` empty), no stash (`git stash list` empty), all branches and tags present on the remote (compare `git branch -vv` and `git tag` with `git ls-remote`), no sensitive files (secrets, `.env`, keys, databases). If a condition is missing, skip it; a repo with local-only commits or with a stash stays under the 5-day rule.
5. **Never touch other agents' working copies with unsaved changes**, even if very old: they are unrecoverable data. **Never delete skills files or folders, nor the agent instruction file**: exclude any name starting with `skill` (including drafts, old, or superseded versions) and the agent instruction file (e.g. `AGENTS.md`); if a skill is no longer needed, disable or update it instead of deleting it, because deleting it removes capabilities agents need. Always also exclude test browsers (`ms-playwright`, `puppeteer`, headless Chrome), databases, configurations, secrets, agent workspaces, and backup archives. Do not touch them even if old: the tools need them or they are only reversible if kept.
6. **Keep recent `uv` and `pip` caches** (files younger than 5 days): they regenerate on their own but would slow down the next installations.
7. **Ask for confirmation for anything ambiguous or large.** If a folder exceeds about 1 GB, is an archive, or you don't know what it contains, report it to the user and wait for the go-ahead before deleting it.
8. **Delete only the confirmed folders**: `rm -rf <dir>` one at a time, never with a broad glob. For caches you can delete only the old files: `find <cache> -type f -mmin +7200 -delete`. For a Git worktree use `git worktree remove <dir>` instead of `rm -rf`, so the Git metadata stays consistent.
9. **If the cleanup is automated, update the existing routine and script** instead of creating new ones: two versions with different thresholds would keep deleting with the wrong rule. Align the threshold to 5 days. After the change, verify the script syntax (e.g. `bash -n <script>`) before reactivating the routine.
10. **Measure after.** Re-run `df -h`, compute the MB/GB freed, and verify that the running processes still work.

## How the user wants the result

- Short answer in English with a table: zone, how much was freed.
- Final line with disk before/after (e.g. from 60% to 52%, GB used and free).
- Explicit list of skipped folders, each with the reason (in use, unsaved Git changes, too recent, backup to keep).
- Warning if the disk stays above 75%.

## How to check

- `df -h` really shows the expected increase in free space.
- The processes that used the skipped folders are still active.
- The kept worktrees and working copies still have their Git changes, including those of other agents.
- Every skipped folder appears in the report with a justification.
- The updated script passes the syntax check (`bash -n`).