name: openclaw-route-messages
description: "Script for chat message intent routing: detects intent and redirects to appropriate handler, reducing wrong API calls and token consumption."

version: 1

## Procedure

1. **Run the routine** at 19:00 Europe/Rome (or manually: `openbot.run_routine openclaw-route-messages`).
2. **The script analyzes** incoming message using keyword mapping for 5 main intents:
   - `token_analysis`: consumption, costs, models reports
   - `triage_jira`: Jira issues, assignments, workflows
   - `prompt_optimization`: prompts, tokens, compression
   - `qa_test`: tests, screenshots, verifications
   - `social_post`: social publications, posts
3. **For each message:**
   - Intent is detected with keyword scoring
   - Is routed to designated handler (e.g. OptimizerBot for tokens, BackendBot for Jira)
   - Output: 1 line JSON with intent, handler, action
4. **Saving:** results saved in `.last-openclaw-YYYY-MM-DD` in agent folder.
5. **Mem0 integration:** detected intents registered for tracking (budget 50K adds/month).

## Constraints
- Fixed time: 19:00 Europe/Rome (after models routine at 19:10).
- Output: 1 JSON line per processed message.
- Keyword mapping: 5 main intents + default.
- No modification to closed or in-review messages without approval.
- Essential tools: keyword detection only, no external API calls in this script.

## Verification
- Manual run: `python openclaw.en.py` must print JSON output for each example message.
- Scheduled run: routine at 19:00 Europe/Rome executes steps 2-4 automatically.
- Expected output: example `{"intent": "token_analysis", "handler": "OptimizerBot", "action": "Route to OptimizerBot for token analysis"}`.

## Notes
- Inspired by `openclaw/openclaw`: lightweight routing for chat messages.
- Integrates with "Weekly Mem0 usage verification" routine to track routings performed.
- Reduces token consumption avoiding wrong handlers (estimate: 15-20% fewer erroneous calls).
- Compatible with all agents: handlers configurable per agent.
