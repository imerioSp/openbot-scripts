# Template: file handoff and anti-sprawl

## Handoff
- One owner per phase.
- If the handoff exceeds a few lines, write it in a file under the handoff folder and communicate only the path.
- The file must contain objective, status, files touched, commands already executed, result and what remains open.
- Do not include secrets, tokens or personal data in the handoff file.

## Anti-sprawl
- Do not create a new agent for a task that an existing skill or script can cover.
- Do not duplicate routines. If a routine is expired or duplicate, propose stopping it, without deleting without approval if the action is irreversible.
- When correcting a recurring error, save the general principle in the shared skill, not the detail of the single case.

## Zero ack
- Do not respond just to say "received", "ok" or "thanks".
- Respond only if a decision, a delivery or a block report is needed.
