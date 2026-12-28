name: agno-memory-integrazione
description: "AgnO script for persistent memory integration: manages cross-turn memory persistence and prompt schema registration in Mem0, reducing context loss between turns."

version: 1

## Procedure

1. **Run the routine** at 18:30 Europe/Rome (or manually: `openbot.run_routine agno-memory-integrazione`).
2. **The script loads** active memories from Mem0 and verifies cross-turn consistency.
3. **For each memory:**
   - Check that `user_id` and `agent_id` are present and consistent
   - Estimate approximate tokens (1 token ≈ 4 Italian characters)
   - Automatic tags based on content (italian, concise, wcag, etc.)
4. **Saving:** all schemas saved in `shared/openbot-scripts/agno/prompt_schema.json`.
5. **Output:** print 1 line with number of memories processed and 1 line with any validation errors.
6. **Mem0 integration:** new memories registered with `add_memory({text: "Memory agno ID X, Y estimated tokens, tag Z", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.

## Constraints
- Fixed time: 18:30 Europe/Rome (before models routine at 19:00).
- Each memory must have `user_id` and `agent_id` mandatory.
- Tags are suggested automatically but modifiable by user.
- Cost: 1 API call per memory (minimum), batch mode available for >5 memories.
- Strict JSON output format: no optional field omitted without reason.

## Verification
- Manual run: `python agno-memory.en.py` must print "Memorie processate: N" and "Valid: True/False".
- Scheduled run: routine at 18:30 Europe/Rome executes steps 2-5 automatically.
- Expected output: example `Memorie processate: 12, Errori: 0` followed by JSON file path.

## Notes
- Inspired by `agno/agno-memory`: persistent memory for agents.
- Integrates with "Weekly Mem0 usage verification" routine to track updated memories.
- Reduces token consumption avoiding context loss between turns (estimate: 15-20% fewer redundancies).
- Compatible with all agents: memories shared via Mem0.
- Reusable: same schemas can be used to generate automatic documentation.
