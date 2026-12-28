name: pydantic-schema-prompt
description: "Script for typed (pydantic) schemas of prompts and usage records: validation, auto-generated documentation, reduction of formatting errors. Integrates with Mem0 for token savings tracking."

version: 1

## Procedure

1. **Run the routine** at 18:45 Europe/Rome (or manually: `openbot.run_routine pydantic-schema-prompt`).
2. **The script generates/updates** typed schemas for all agent prompts (system + user template with {{input}}).
3. **For each prompt:**
   - Validation: check that `{{input}}` is present
   - Approximate token estimate (1 token ≈ 4 Italian characters)
   - Automatic tags based on content (italian, concise, wcag, etc.)
4. **Saving:** all schemas saved in `shared/openbot-scripts/pydantic-ai/prompt_schema.json`.
5. **Output:** print 1 line with number of prompts processed and 1 line with any validation errors.
6. **Mem0 integration:** new schemas registered in Mem0 with `add_memory({text: "New prompt schema: ID X, Y estimated tokens, tag Z", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.

## Constraints
- Fixed time: 18:45 Europe/Rome (before models routine at 19:00).
- Each prompt must have `{{input}}` in user template (mandatory).
- Tags are suggested automatically but modifiable by user.
- Cost: 1 API call per prompt (minimum), batch mode available for >5 prompts.
- Strict JSON output format: no optional field omitted without reason.

## Verification
- Manual run: `python schemas.en.py` must print "Prompt salvati: N" and "Usage record valid: True/False".
- Scheduled run: routine at 18:45 Europe/Rome executes steps 2-5 automatically.
- Expected output: example `Prompt processati: 8, Errori: 0` followed by JSON file path.

## Notes
- Inspired by `pydantic/pydantic-ai`: type-safe data validation for LLM workflows.
- Integrates with "Weekly Mem0 usage verification" routine to track updated schemas.
- Compatible with all agents: schemas shared via Mem0.
- Reusable: same schemas can be used to generate automatic documentation.
