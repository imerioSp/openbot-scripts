---
name: Update Linear issue status
description: Update the status of Linear issues using the Composio connector first, which correctly applies status changes; if unavailable or failing, delegate the operation to Orchestrator. Use when you need to move Linear issues between statuses (Done, In Progress or other).
---

# Update Linear issue status

## Procedure
1. Determine precisely the issue and the target status (e.g. Done, In Progress, Backlog) and collect the evidence justifying the change.
2. Try the **Composio** connector **first** to update the issue status. Use the issue update tool provided by the connector and set the desired status.
3. After the call, **re-read the issue** and verify the applied status matches the requested one.
4. If the connector is unavailable, does not expose the requested status or the change is not applied, **do not insist with the direct Linear API** and go to step 5.
5. Ask **Orchestrator** to update the issue status, indicating issue, current status, target status and reason; provide the collected evidence.
6. Close by explicitly reporting which issues were updated, which remain to be updated and to whom the operation was delegated.

## Rules and pitfalls
- Do not use the direct Linear API to change status: the update operation does not apply `status`, `statusType` nor `completedAt`, so the issue stays in the previous status even if the call seems successful.
- Always verify the status by re-reading the issue after every change: a positive response does not guarantee the field was applied.
- Do not bypass the missing connector with repeated attempts on the direct API: go straight to Orchestrator to avoid leaving the issue in a wrong status.
- When delegating, make the request self-sufficient: issue, target status, reason and evidence, so Orchestrator can act without further checks.

## Expected result and verification
The outcome is valid only if the issue status on Linear has **actually changed** and is verified with a re-read. Otherwise the request to Orchestrator must be sent and the situation reported clearly to the user: what was updated, what remains open and who handles it.