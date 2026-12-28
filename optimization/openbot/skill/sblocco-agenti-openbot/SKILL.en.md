---
name: "Unblock OpenBot agents"
description: "Unblocks OpenBot agents stopped by an internal service error:
  first check for local errors with Configuratore, then report to the platform and
  ask the user for a restart, finally re-run the tasks left pending. Use it
  when an agent answers 'Internal service failure' or a turn fails due to a
  service error."
---

# Unblock OpenBot agents for internal service error

## When to use
- An agent is `blocked` with `Internal service failure`.
- A turn failed due to a storage or service error and the user's request was left without a response.
- Do not use for already known local configuration errors.

## Procedure
1. Note the pending tasks: blocked agents, failed turns, user requests without a response.
2. Ask Configuratore to check for local errors on the server. Wait for the answer. Do not inspect logs or repair the service yourself.
3. If Configuratore finds local errors, let them resolve them or indicate the next step; do not ask for a restart until the cause is clear.
4. If there are no local errors, tell the user it is an OpenBot service error. Ask them to report the problem to the platform team and restart the service. Provide the link https://github.com/openbot-hub/openbot/issues/new/choose and a report with error, agents involved, Configuratore verification and timestamp.
5. If the user asks, you can also ask Orchestratore for support to confirm the block and possible actions.
6. After the restart declared by the user, send verification messages to the blocked agents. Wait for an explicit confirmation; do not consider unblocked without a response.
7. If an agent confirms it is unblocked, immediately re-run the pending tasks. Collect results and report any manual actions or limits.
8. If no one responds, inform the user that the service may not be back online and wait for confirmation or a new response.
9. Do not repair the service or logs; do not change other agents' routines without explicit request.

## Verification
- Every previously blocked agent has responded or executed the pending task.
- Results are reported with evidence and residual manual actions.
