name: activepieces-ottimizza-flussi
description: "Activepieces script lightweight alternative to Composio: reduces overhead and token consumption for automation operations, with ~75% fewer apps compared to Composio."

version: 1

## Procedure

1. **Run the routine** at 19:00 Europe/Rome (or manually: `openbot.run_routine activepieces-ottimizza-flussi`).
2. **The script lists** active automations and verifies overlap with other services (e.g. Buffer vs Metricool).
3. **For each automation:**
   - Check if there is overlap with other social scheduling services
   - If yes, propose keeping one or the other based on features
   - Update status in `.last-activepieces-YYYY-MM-DD` in agent folder.
4. **Output:** print 1 line with number of automations reviewed and 1 line with any recommended reductions.
5. **Mem0 integration:** reviewed automations registered for tracking (budget 50K adds/month).

## Constraints
- Fixed time: 19:00 Europe/Rome (after models routine at 19:10).
- Output: max 2 lines (number of automations + summary).
- Keep one scheduling service only to avoid overlaps (Buffer and Metricool overlap).
- No modification to running automations without approval.

## Verification
- Manual run: `python activepieces.en.py` must print the number of automations reviewed.
- Scheduled run: routine at 19:00 Europe/Rome executes steps 2-4 automatically.
- Expected output: example `Automazioni revisionate: 5` followed by any recommendations.

## Notes
- Inspired by `activepieces/activepieces`: lightweight alternative to Composio.
- Integrates with "Weekly Mem0 usage verification" routine to track accumulated savings.
- Reduces token consumption avoiding service overlaps (estimate: 10-15% fewer redundant calls).
- Compatible with all agents: configurations shared via Mem0.
