---
name: checklist-rimozione-provider
description: Removes an AI provider from every point, not just config files, and verifies before declaring it removed. Use it when a provider must be deactivated or eliminated from OpenBot/OpenCode.
---

# Provider removal checklist

## Expected outcome
The provider is gone from every point, not just files, and the "removed" declaration is verified.

## Procedure
1. Search the provider everywhere: `opencode.json`, provider-runtimes, OpenBot catalog, saved API keys, MCP server, environment variables and primary/fallback models of each agent.
2. Also check app settings, not just files: providers, models and keys can remain in the UI.
3. Before touching, note every path found and set aside a copy of the entries.
4. Remove in order: agents (primary and fallback), catalog/runtime, keys, leftover files.
5. Verify after: no agent uses it, the catalog does not list it, no key remains.
6. Only then declare "removed", listing the verified points and those you could not check.

## Constraints
- Do not delete data you cannot reconstruct: move it to a backup.
- If a point is not verifiable, say so instead of declaring the operation complete.
- Never share keys or secrets in chat.

## Verification
A final search of the provider name or id returns nothing in the checked paths.