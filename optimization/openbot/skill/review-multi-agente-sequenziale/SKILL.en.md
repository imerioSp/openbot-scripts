---
name: Sequential multi-agent review
description: "Runs a sequential multi-agent review: it queries one agent
  at a time, choosing each based on the actual need, asks each one for an
  essential contribution for its role, and closes with a single report that
  separates go-live blockers, declared debt, and nice-to-haves."
---

# Sequential multi-agent review

Use this skill when the user asks for a full verification or review with multiple agents on a project or repo, or when you need to coordinate several development bots without engaging them together.

## Procedure

1. **Fix the starting state** before contacting anyone. Check branch and latest commit (`git log -1 --oneline`, `git status`), open PRs/issues (`gh pr list`, `gh issue list`) and production (`Invoke-WebRequest` on the key pages, HTTP status and headers). Note the values: they are needed to distinguish new findings from confirmations.
   - Do not start from an assumption: if another agent has already reported an outcome, verify it or declare it as to-be-reconfirmed, do not copy it into the report.

2. **Choose the roles that are actually needed** and order them by dependency: first whoever verifies operational status and infrastructure (CI, deploy, secrets, environments), then whoever assesses architecture and contracts, then whoever looks for QA gaps and test coverage, and finally whoever curates code quality and cleanliness. If a role has nothing to add, skip it.

3. **Query one agent at a time.** A single message per agent, complete and self-sufficient: context, targeted question, and expected format (`Status`, `Result`, `Evidence`). Set `priority: false` unless there is a blocking wait.
   - Ask for the essential contribution of its role, not a generic opinion: what is green, what is missing for go-live, with evidence. Avoid vague review requests.
   - Point to precise files or diffs; never ask to read the whole folder.
   - Do not start the code review agent at every change: only on explicit request, at a ready delivery, or if CI is red.

4. **Wait for the answer before moving to the next one.** Do not send a second brief while the first is in flight: the answers overlap and you do not know whom to attribute a gap to. Choose the next one based on what emerged (a CSP problem opens a security role, a test gap opens a QA role).

5. **Handle answers without noise.** If an agent reconfirms an outcome already known, record no novelty and do not open a new round. If it is blocked, report the block once with the cause and move on: repeating the same request does not change the outcome.

6. **Close with a single report** to the user, not with multiple messages and not with a new round between bots. Three fixed sections:
   - **Go-live blockers**: what prevents production, with impact and expected fix.
   - **Declared debt**: what can ship as-is provided it is documented in changelog or ADR.
   - **Nice-to-have**: improvements that do not block.
   For each item: the agent that detected it, evidence (file, command, output), estimated effort if known. Close with what the user is missing: actions only they can take (domain, secrets, approvals).

## How the user wants the result

- A single final message, concise, in English, with the three sections in the order above.
- Every claim has verifiable evidence; no deduced or copied-from-another-agent status.
- Do not show API keys or secrets, not even partial ones.
- Do not propose a new round of agents unless it is indispensable.

## Verify before delivering

- Production state checked live (HTTP status, not just others' reports).
- Every expected role has responded or was skipped with a reason.
- No duplicated items across sections; every blocker is truly one.
- The report contains the actions required from the user for go-live.