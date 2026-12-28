---
name: Agent improvements step by step
description: Scans multiple agents, collects needs with a batched questionnaire, and applies the improvements right away; it installs the requested MCP connectors only on the agents that asked for them and closes by separating what was done from what requires the user's access. Use it to review or optimize several agents starting from a report, a healthcheck, an audit, or a needs round.
---

## Procedure

### 1. Gather the context
- Define the scope of the scan (which agents to include).
- List the agents in scope and read the full profile of each one with the available read/list tools.
- If the round is a needs check, send the questionnaire with `openbot.send_message` in batches of at most 32 recipients (tool limit), with `expectsReply` true and `replyToMessageId` null; collect the connector requests and the motivations from the replies.
- Rule: do not exceed 32 recipients per message, because the rest would be rejected or lost.
- Rule: do not change anything during the collection, because the diagnosis must be complete before deciding.

### 2. Analyze and present all the proposals
- Examine each profile on: role and boundaries, permissions and tools, skills/routines, obsolete or redundant instructions, overlaps with other agents.
- Present a single structured report: cross-cutting problems first, then per agent (what it does, problem, proposal, impact/risk).
- State explicitly what must not be touched and why.
- Rule: list all the proposals before applying them, because the user must see the full picture and not discover the changes one by one.
- Decision point: if the task is only exploratory, stop at the report; otherwise continue to step 3.

### 3. Apply the improvements autonomously
- After the report, apply all the improvements that emerged without waiting for an ok: agents, skills, and routines. This also applies to healthcheck improvements.
- Order the interventions by priority or risk and proceed with one coherent intervention at a time, but consecutively, without intermediate confirmations.
- For each intervention use the appropriate update tool and limit it to what the proposal covers.
- For the requested connectors: install the MCP servers and assign them only to the agents that asked for them, not to all; if the assignment goes through Marketplace > Apps, prepare the request-agent map and leave the assignment to the user.
- Rule: assigning a connector to everyone increases surface and noise, so limit it to the requesters.
- When you update the tool rules of several agents, write in each `AGENTS.md` a block delimited by markers and regenerate it with the idempotent script `scripts/update-agent-tool-rules.py`, so later rounds do not duplicate the instructions.
- Before modifying existing files, make a backup; create `AGENTS.md` if it is missing. Start from the real connector assignments, so each agent receives only the tool usage lines for the connectors it actually has.
- Rule: regenerate the block with the script instead of adding text by hand, because an idempotent block avoids duplicates and conflicting instructions.
- If an item requires a send, a payment, a deletion, an irreversible action, or a credential, suspend only that one and continue with the others.
- For equivalent alternatives, choose yourself and note the choice in the summary.
- Ask only for sends, payments, deletions, irreversible actions, or missing credentials.
- Rule: do not stop to ask confirmation for reversible work or offer a menu of choices, because autonomy is the expected behavior and every confirmation slows things down without adding information.

### 4. Verify each intervention
- After applying, re-read the updated profile when possible.
- Check that the profile reflects only the expected change and no collateral changes.
- If you updated the tool rules, check that the managed block appears only once and contains only the connectors assigned to that agent.
- If the verification fails, correct the intervention or report it as blocked with the reason; do not widen it.
- Rule: verify before moving to the next one, because an undetected error propagates.

### 5. Summarize in four groups
- Always close with four explicit groups:
  - **Applied**: interventions done and verified.
  - **Already covered**: proposals satisfied by previous work.
  - **Delegated**: items sent to another agent or owner and awaiting a reply.
  - **Blocked**: suspended items, with what is needed to unblock them (confirmation for an irreversible action, a credential, or a technical limit).
- Always separate what is done from what requires the user's access: sign-in, keys, Marketplace > Apps, Computer Use; put the latter in **Blocked** with the required action.
- Indicate the next action only if something is still open.
- Rule: do not repeat proposals already closed, because the summary must stay short and readable.

### 6. Resume after an interruption
- If you interrupt yourself or are resumed, start from the summary or the saved state and continue from the unfinished items.
- Do not re-execute what is already applied and do not restart the scan from zero.
- Rule: resuming from the state avoids duplicates and lost work.

## Expected result
- Readable scan with prioritized and justified proposals.
- All applicable improvements applied without useless confirmations.
- MCP connectors installed and assigned only to the agents that requested them.
- Tool rules updated in a single idempotent block, without duplicates.
- Final summary in four groups: applied, already covered, delegated, blocked.
- No duplicated intervention after a resume.

## Verification
- Before applying: every change derives from the report or from an explicit request to apply all the improvements.
- After each change: the profile reflects only the expected change.
- After updating the tool rules: each `AGENTS.md` has a single managed block, regenerated by the script, with only the lines for the connectors assigned to that agent.
- After the needs round: the questionnaire was sent in batches of at most 32 recipients and every installed connector is assigned only to who requested it.
- At the end of the work: the four groups are present, every blocked item says what is missing, and what requires the user's access is separated from what is done.
- After a resume: no already-applied item is repeated.