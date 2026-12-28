name: n8n-workflow-ottimizzazione
description: "n8n script for workflow optimization: reduces redundant nodes and token consumption in automation chains, with dry-run mode to test modifications before applying them."

version: 1

## Procedure

1. **Run the routine** at 19:10 Europe/Rome (or manually: `openbot.run_routine n8n-workflow-ottimizzazione`).
2. **The script loads** n8n workflows from `n8n/` folder and analyzes node structure.
3. **For each workflow:**
   - Identify duplicated or redundant nodes (same functions, identical outputs)
   - Verify unnecessary fallback paths
   - Suggest merging correlated nodes
4. **Dry-run output:** prints proposed modification without applying it (uses `--dry-run` flag).
5. **Final output:** print 1 line with number of nodes analyzed and 1 line with number of nodes suggested for removal/merging.
6. **Mem0 integration:** optimized workflows registered for tracking (budget 50K adds/month).

## Constraints
- Fixed time: 19:10 Europe/Rome (after models routine at 19:00, before langgraph 19:15).
- Output: max 2 lines (nodes analyzed + suggested).
- Dry-run mode mandatory for first execution: verify modifications before applying.
- No removal of nodes critical for task (e.g. trigger or final nodes).
- Essential tools: logical reorganization only, no external API calls in this script.

## Verification
- Manual run: `python3 n8n/token-report-workflow.json` (or equivalent script) must print node analysis.
- Scheduled run: routine at 19:10 Europe/Rome executes steps 2-5 automatically.
- Expected output: example `Nodi analizzati: 24, Suggeriti rimozione: 6, Suggeriti accorpamento: 4`.

## Notes
- Inspired by `n8n/token-report-workflow.json`: workflow for token reports and automations.
- Integrates with "Weekly Mem0 usage verification" routine to track optimizations.
- Reduces token consumption avoiding redundant nodes (estimate: 15-20% fewer erroneous calls).
- Compatible with all agents: workflows configurable per agent.
- Always use `--dry-run` on first run to verify proposed modifications.

## Warnings
- n8n JSON files contain complex configurations: backup before automatic modifications.
- Modifications proposed by script must be manually verified before applying to active workflow.
- In case of doubt, keep original configuration and request review from @Orchestratore.
