---
name: Deleted agent recovery
description: Recreates an agent accidentally deleted with the same profile,
  model, and access, recovers routines and skills, and declares what is not
  recoverable. Use it when an agent has been deleted and needs to be restored
  without reactivating incompatible routines.
---

# Deleted agent recovery

## Procedure
1. **Identify the deleted agent.** Use the id provided by the user; if missing, search the event log by name and owner. If results are ambiguous, ask a single clarification question. Rule: do not declare chat, files, or memory recoverable, because deletion is definitive.
2. **Recreate the agent.** Copy profile, description, model/provider, and access/connectors from the old agent. Verify the new agent's configuration before proceeding. Rule: do not change model or permissions, otherwise it is not an equivalent recovery.
3. **Recover routines from the database event log.** Filter events on the old id and reconstruct the routines. Rule: do not invent missing routines; if the log does not contain them, declare it.
4. **Reassign skills.** The shared library stays intact: reassign the known ones; if the exact list is not recoverable, assign the most suitable for the role and say so. Rule: do not present the selection as the original list.
5. **Recreate routines paused and check compatibility.** Before activating them, verify operating system, shell, and paths against the host. Rule: do not activate a routine written for another system (e.g. PowerShell and Windows paths on a Linux server), because it would fail or could move/delete wrong data; propose adapting it or leaving it paused.
6. **Run a light check.** Assign the new agent a short read-only task to confirm environment and model. Rule: no changes during the first check.
7. **Report to the user in a single message.** List recreated routines, reassigned skills, what is lost, and open choices (adapt or leave paused). Rule: no keys or secret values in the summary.

## How the result should be
Concise, in English, action-oriented: what was recovered, what is not recoverable, what the user must decide. Do not promise a complete recovery if it is not.

## Verification
- The agent exists with equivalent profile, model, and access.
- Recovered routines are present, paused, and already checked for OS/shell.
- Shared skills are assigned.
- The user has received a single summary with declared losses and next choices.