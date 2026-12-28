---
name: Workflow Creation from Routine
description: "Converts active routines into OpenBot workflows: lists routine_id,
  title, time/timezone, agentId, and instruction of each active routine, asks
  the user to create the workflow in chat (trigger, agent node, output notify
  node, edges) and then to pause the original routines. Use to migrate routines
  without duplicating executions."
---

# Workflow Creation from Routine

## Procedure

1. Read your own routines
   - Run `openbot.list_routines` without `agentId`.

2. Read other agents' routines
   - For each owning agent, get the `agentId` with `openbot.list_agents`.
   - Run `openbot.list_routines agentId=<id>` for each agent.

3. Read channel routines
   - Open the read-only database `/data/.config/OpenBot/openbot.db`, tables `projection_channel_routines` and `projection_agent_routines`.
   - If not accessible, report it.

4. Verify existing workflows
   - For each routine found, run `openbot.read_workflow` with the routine's title.
   - If a workflow with the same title already exists, skip the conversion.

5. Convert routines not yet converted
   - For each one, list for the user: `routine_id`, title, time, timezone, `agentId`, full instruction.
   - Ask the user to create the workflow in the OpenBot chat with `openbot.edit_workflow` without `workflowId`, passing:
     - `title` = routine name
     - `trigger` = same time and timezone as the routine
     - `agent` node = same `agentId` and same instruction as the routine
     - `output` node = `target: notify`
     - `edges`: trigger → agent → output
   - After workflow creation, pause the original routine:
     - own → `openbot.update_routine active:false`
     - another agent's → `openbot.send_message` to the owner asking to set `active:false`, with no other changes
     - channel → note "to be done by a person in the channel" (channel routine changes require a direct human request in the channel).

6. Report the outcome
   - List workflows created, routines paused, pause requests sent to owners, and channel routines blocked pending human action.

## Rules

- Do not use `openbot.edit_workflow` from an agent: only a person directly in the OpenBot chat can create, delete, or run a workflow. Do not retry, the operation remains denied.
- Do not delegate to Configuratore: it is also an agent and encounters the same block.
- List all routines to the user before asking for workflow creation, so conversions are not skipped.
- Create the workflow before pausing the original routine, so execution is not left uncovered.
- Do not modify channel routines from an agent: they require direct human requests in the channel.
- Do not include dates, PR or issue numbers, user quotes, secrets, or personal data in the report.

## Expected result and verification

- Each active routine has a corresponding workflow with same title, trigger, agent, instruction, and output notify node.
- Converted original routines are paused (`active:false`).
- The report lists workflows created, pauses made, requests sent to owners, and channel routines pending human action.