---
name: Branch and deploy cleanup
description: "Runs periodic cleanup of Git branches and Vercel deploys older than 7 days: it deletes only the safe ones, lists the ones to decide on, and reports deleted and skipped items with the reason. Use it for approved weekly cleanups or when obsolete branches and previews need to be freed."
---

# Git branch and Vercel deploy cleanup

## Procedure

1. **GitHub inventory.** List the user's repos: exclude forks, archived, and those without recent pushes. Use the GitHub MCP server; if a tool is missing, use the already authorized Composio GitHub connector.
   - Do not work around a missing tool with the shell: deletions must go through an authorized and traced connector.

2. **Per-repo data.** For every non-default branch note: date of the last commit, whether it is protected, the state of the linked PR (open/closed/merged), and whether the branch tip matches the PR head.
   - If the API does not return the date, mark the branch as "undated": do not guess and do not delete it.

3. **Decision.** Delete a branch only if all hold: last commit >7 days, not protected, not default, merged PR whose tip matches the head.
   - Never delete default, protected, or open-PR branches.
   - Merged PR but with extra commits after the merge (tip ≠ head): do not delete, report.
   - Old unmerged branches: only list them.

4. **Deletion.** Perform the deletes with the available tool. If the GitHub MCP server has no delete, use the Composio GitHub connector. If neither has the delete, stop and report which tool is needed.
   - Do not use the shell to compensate, because it bypasses permissions and action tracing.

5. **Branch verification.** Count the branches per repo before and after; confirm the number deleted, the errors, and that default and protected branches still exist.

6. **Vercel.** List the deploys per project. Never touch: production deploys, deploys linked to custom domains, the 5 most recent deploys per project. Delete only previews older than 7 days.
   - If the Vercel connector is not connected or the delete tool is missing, report and skip: do not work around it.
   - Old production deploys stay, even if very old.

7. **Report.** List the deleted items per repo, the skipped ones with reason (unmerged, open PR, tip ≠ head, undated, protected), and the deploys touched. Close with `✅ **Lavoro completato**` or `⏳ **Lavoro in corso**` with the reason.

## Result format

- Short report in English, bulleted list: deleted items first, then skipped ones with reason.
- Do not ask for confirmation for what the routine has already approved; ask only for ambiguous cases.
- Do not list untouched branches or deploys except as "skipped with reason".

## Final checks

- Branch count before/after consistent with the declared number.
- Default and protected branches still present.
- No production deploy or custom-domain deploy deleted.
- Last line exactly `✅ **Lavoro completato**` or `⏳ **Lavoro in corso**` with the reason.