name: smolagents-ottimizza-prompt
description: "Script to optimize prompts using an essential toolset (smolagents): reduces tokens and cost while maintaining quality. Reuses compression logic from hermes-agent."

version: 1

## Procedure

1. **Run the routine** at 18:30 Europe/Rome (or manually: `openbot.run_routine smolagents-ottimizza-prompt`).
2. **Insert the prompt** to optimize (or pass a .prompt file as argument).
3. **The script removes:**
   - Duplicate lines and excessive placeholders
   - Non-essential instructions
   - Reduces to 1-2 representative examples instead of many
4. **Sets a maximum token limit** (default 2000, adjustable).
5. **Output:** print 1 line with optimized prompt and 1 line with token savings.
6. **Save** optimized version in `.last-smolagents-YYYY-MM-DD` in agent folder.

## Constraints
- Fixed time: 18:30 Europe/Rome (before models routine at 19:00).
- Output: max 2 lines (optimized prompt + meta).
- Expected token reduction: minimum 10%, target 30% for long prompts.
- No removal of task-critical instructions (e.g. WCAG rules, requested formats).
- Essential tools only: db_query, token_count, format_output.

## Verification
- Manual run: `python smolagents.en.py` must print optimized prompt and token savings.
- Scheduled run: routine at 18:30 Europe/Rome executes steps 2-5 automatically.
- Expected output: example `Risparmio: 150 token (25% riduzione)` followed by compressed prompt.

## Notes
- Inspired by `huggingface/smolagents`: lightweight framework for agents with minimal tools.
- Integrates with "Weekly Mem0 usage verification" routine to track accumulated savings.
- Compatible with all agents: savings accumulate on Mem0.
