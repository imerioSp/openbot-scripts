name: langgraph-ridisegno-chain
description: "LangGraph script for agent chain redesign as graph with limited retries: reduces redundant API calls and token consumption by reorganizing models into directed acyclic graphs."

version: 1

## Procedure

1. **Run the routine** at 19:15 Europe/Rome (or manually: `openbot.run_routine langgraph-ridisegno-chain`).
2. **The script loads** agent chains from existing backup/config files.
3. **For each chain:**
   - Extracts unique nodes with their respective models
   - Creates fallback and limited retry edges between models
   - Orders free-tier models before paid ones
   - Removes duplicate nodes or unnecessary long chains
4. **Output:** print 1 line with number of redesigned chains and 1 line with resulting graph in readable format.
5. **Saving:** results saved in `.last-langgraph-YYYY-MM-DD` in agent folder.
6. **Mem0 integration:** redesigned graphs registered for tracking (budget 50K adds/month).

## Constraints

- Fixed time: 19:15 Europe/Rome (after models routine at 19:00).
- Output: max 2 lines (number of chains + graph summary).
- Free-tier priority: free models must appear before paid ones.
- No removal of models critical for the task (e.g. main models for quality).
- Essential tools: logical reorganization only, no external API calls in this script.

## Verification

- Manual run: `python chain-redesign.en.py` must print number of chains analyzed and resulting graph.
- Scheduled run: routine at 19:15 Europe/Rome executes steps 2-4 automatically.
- Expected output: example `Catene ridisegnate: 36` followed by summary of new graphs.

## Notes

- Inspired by `langchain-ai/langgraph`: framework for agent graphs with limited retries.
- Integrates with "Weekly Mem0 usage verification" routine to track redesigns performed.
- Reduces token consumption avoiding redundant model calls (estimate: 20-25% less).
- Compatible with all agents: graphs configurable per agent.
- Resulting graphs can be applied by updating `catene-agenti*.json` files.
