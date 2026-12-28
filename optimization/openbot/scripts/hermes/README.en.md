name: hermes-extraction-patterns
description: "Hermes script for skills/triggers/output pattern extraction: extracts recurring patterns from agent prompts/instructions, reduces repetitions and improves output quality."

version: 1

## Procedure

1. **Run the routine** at 18:45 Europe/Rome (or manually: `openbot.run_routine hermes-extraction-patterns`).
2. **The script analyzes** agent prompts and instructions to detect recurring patterns.
3. **For each prompt/instruction:**
   - Identify structural patterns (format, tone, requested structure)
   - Remove non-essential repetitions
   - Suggest optimizations to reduce tokens maintaining quality
4. **Saving:** extracted patterns saved in `shared/openbot-scripts/hermes/extracted-patterns.json`.
5. **Output:** print 1 line with number of extracted patterns and 1 line with any optimization suggestions.
6. **Mem0 integration:** extracted patterns registered for tracking (budget 50K adds/month).

## Constraints
- Fixed time: 18:45 Europe/Rome (before models routine at 19:00).
- Each pattern must have a unique identifying label.
- Optimizations are suggested but not imposed: final decision by user.
- Cost: 1 API call per batch of prompts (minimum), batch mode available for >10 prompts.
- JSON output format: label, description, token_risparmio_stimato.

## Verification
- Manual run: `python skills-patterns.en.py` must print "Pattern estratti: N" and "Suggerimenti: M".
- Scheduled run: routine at 18:45 Europe/Rome executes steps 2-5 automatically.
- Expected output: example `Pattern estratti: 8, Suggerimenti: 3` followed by JSON file path.

## Notes
- Inspired by `hermes/skills-patterns`: pattern extraction for Italian agents.
- Integrates with "Weekly Mem0 usage verification" routine to track extractions.
- Reduces token consumption removing unnecessary repetitions (estimate: 10-15% less for long prompts).
- Compatible with all agents: patterns configurable per agent.
- Reusable: same patterns can be applied to similar prompts in the future.
