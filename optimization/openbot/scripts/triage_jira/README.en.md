name: triage-jira-myp-veloce
description: "Script for fast Jira MYP issue triage: reads assigned/unassigned issues, generates 1 comment per bot, updates status/assignee if tool allows. Reuses logic already written in "Triage issue Jira e KDP" routine outbox (23/12 07:00)."
version: 1

## Procedure

1. **Run the routine** at 07:00 Europe/Rome (or manually: `openbot.run_routine triage-jira-myp-veloce`).
2. **Read Jira issues** assigned to current bot using available Jira tool in Composio (or via API if configured).
3. **For each issue:**
   - If status = "To Do" and no assignee: set assignee to current bot and add comment "🤖 Automated triage: assigned to current bot for review".
   - If status = "In Progress" for >48h without updates: change status to "Blocked" and add comment "⚠️ Block reported: no updates for 48h".
   - If issue already triaged today: skip (check run date).
4. **Update status/assignee** only if Jira tool allows it (permissions check).
5. **Output**: print 1 line per triaged issue: `ID: XXXX - Stato: YYYY - Assegnato a: ZZZZ`.
6. **Do not modify closed or In Review issues** without explicit approval.

## Constraints
- Fixed time: 07:00 Europe/Rome (before models routine at 07:40).
- Output: max 1 line per triaged issue.
- Tool: Composio Jira (ISP91) or API key in Vault.
- Idempotency: check current run date before modifying.
- No modification to closed/In Review issues without Imerio approval.

## Verification
- Manual run: `python triage_jira.en.py` must print lines `ID: XXXX - Stato: YYYY - Assegnato a: ZZZZ`.
- Scheduled run: routine at 07:00 Europe/Rome executes steps 2-5 automatically.
- Expected output: example `IME-123 - Stato: Blocked - Assegnato a: BackendBot`.

## Notes
- Reuses logic already written in "Triage issue Jira e KDP" routine outbox (23/12 07:00).
- If Jira tool not available, report "Tool Jira non configurato: salta triage".
- Token budget: minimum (1 API call per issue).
