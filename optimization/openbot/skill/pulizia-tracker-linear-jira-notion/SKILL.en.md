---
name: Linear Jira Notion tracker cleanup
description: "Periodic cleanup routine for Linear, Jira, and Notion: it deletes only tasks that are truly closed or abandoned for more than 7 days without changes, archives recent history, and preserves backlog and planned features. Use it when the user asks to clean up the trackers or to set up a daily routine."
---
# Linear, Jira, Notion tracker cleanup

## Goal
Remove only tasks that are truly closed or abandoned, keep the useful history, and do not touch work that is still planned.

## Classification criteria
Always apply `updated` (last modification), not the creation date.

| Class | Condition | Action |
|---|---|---|
| Delete | Final state (Done, Closed, Canceled, Won't Do, Duplicate) or abandoned, and no changes for more than 7 days | Deletion |
| Archive | Closed or completed 7 days ago or less | Archiving |
| Leave | Backlog, Todo, In progress, In review, scheduled, planned feature, with active assignee or open links | No action |
| Doubt | Unclear criteria, relevant comments or attachments, links to open items | Report, do not touch |

Rule: an old task that is still modified or scheduled is not a candidate, because age alone does not indicate abandonment.

## Procedure

1. **Connect via MCP** to the Linear, Jira, and Notion connectors. Use the browser or direct APIs only if the connector does not offer the operation, because the connector is the fastest and safest route.

2. **Read-only inventory** for each platform: filter by final or abandoned state and `updated` older than 7 days. For each item record: id, title, state, last modification, number of comments, attachments, subtasks, links, and assignee.

3. **Classify** each item in the Delete / Archive / Leave / Doubt table, separating the results per platform.

4. **Verify every candidate before deleting**: open the detail and check comments, attachments, subtasks, child pages, linked items, and references from other items. Deletion is permanent and takes comments and history with it, so a promising title is not enough.

5. **Do a dry-run**: show the table with counts and proposed actions, then ask for explicit confirmation. Do not delete anything without a user ok or without an already-approved rule.

6. **Do the archivals first**, which are reversible, then the deletions. Note the outcome for each id (done, skipped, error).

7. **Verify after the operation**: recount the items, check for permission or lock errors, and confirm that backlog and planned features are intact. If you deleted items, verify with a search that they no longer exist. Record the examined ids in the shared log to avoid re-proposing them in later rounds.

8. **Report** a final table per platform with deleted, archived, left, doubtful, and requests to the user.

## Per-platform rules

- **Linear**: archive recent Done items; delete only canceled ones, exact duplicates, and never-used onboarding templates. For duplicates keep the canonical item and link the others before deleting them, because otherwise you lose the context.

- **Jira**: prefer archiving over deletion. Do not delete a parent with open subtasks or ones recently closed, because the operation may involve the children. Check bugs in a final state with no updates for more than 7 days. If the Jira connector does not offer issue archiving, do not replace it with deletion without the user's explicit consent: propose archiving and proceed with deletion only after a clear confirmation. After the operation, verify with a search that the issues no longer exist and record the examined ids in the shared log to avoid re-proposing them in later rounds.

- **Notion**: use the trash (recoverable) instead of permanent deletion. Do not delete a page with child pages or inline databases without inspecting them, because it takes linked content with it.

## Daily routine

- Run one round per day, preferably outside working hours (Europe/Rome).
- Each round, analyze only the items in a final state modified since the last round and those that now exceed 7 days, to avoid repeated work.
- Keep a log of already-examined ids: the routine must be idempotent and not re-propose the same items.
- Automatically apply only the approved rules; everything else stays in dry-run with a confirmation request.
- If the platform gives lock or permission errors, stop that branch and report it instead of forcing.

## Result format

```
Piattaforma | Id | Titolo | Stato | Ultima modifica | Classe | Azione | Esito
```
Close with the totals per class and the open questions.

## Final checklist

- [ ] Criterion based on last modification and final state
- [ ] Every candidate inspected before deletion
- [ ] Recent closed history archived, not deleted
- [ ] Backlog and planned features intact
- [ ] Confirmation recorded for deletions
- [ ] Report with outcomes and doubts