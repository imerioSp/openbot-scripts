---
name: Agent model reassignment
description: "Reassigns AI models to agents safely: reads the full
  catalog, sets free primaries, orders fallbacks free-first, excludes
  Ember 1.1, and closes every chain with an antigravity Gemini chosen by role.
  Use it when modifying models or fallbacks of one or more agents, or when an
  agent is blocked by the free pool limit."
---

## Procedure

1. **Read before touching anything.** Read profiles, model configuration and active providers. Do not propose changes without knowing what is actually available. (Many free models exist only on some providers.)
2. **Verify the exact provider in the catalog.** For free Cloudflare models the provider is `opencode`, not `openrouter`; use the exact catalog ID with its provider. A provider mismatch makes the update fail. Before declaring a fallback entry dead, compare with OpenBot's full catalog, not with OpenCode runtime's partial one: in the OpenBot catalog many entries exist and `antigravity` shows as configured. **`opencode` and `opencode-go` are different catalogs with the same key**: do not treat them as different providers/keys; choose the catalog based on the available and stable model. **"Free" in the price list is not enough:** make a minimal real call (or check a recent test) before assigning a free model. An account may have exhausted credits and answer 402/429 even on a free model: in that case do not assign it and flag the account, not the model.
3. **Classify each agent by role** (coding, code review/security, high reasoning, logic/analysis, fast/operational, orchestrator, agent design). The choice depends on the work, not on the name.
4. **Inspect the current configurations** and note: paid primary, primary repeated as fallback, models no longer available, effort `none`/inadequate, wrong free->paid order.
5. **Also check models inside workflows** (every time you verify all agents' models): `openbot.list_workflows`, then `openbot.read_workflow` on each one and look for `llm`, `condition`, `image` nodes with explicit `provider`/`model`. Assess whether to use them as-is, replace with a free one, or keep a stronger model:
   - Node with a KO model, no longer available, or paid for a simple job (e.g. a yes/no condition): propose a suitable free one.
   - Node that decides merge, deploy, sends, or expenses: do not change on your own; propose the replacement with an example and ask the user for confirmation.
   - Node without explicit model: it inherits the agent's model, so it aligns itself with the chains.
6. **Propose the reassignment** (table per role): primary always free; reserve chain with at most 8 models, all free first and paid only at the end. **Limited free budget exception** (e.g. free credit/tokens exhausted but real): you may put that model as primary only on 1-2 critical agents and as first fallback on the others, so as not to burn the budget; declare the limit and the date/condition to return to free. **Never use Ember 1.1**: it blocks turns, so remove it from every chain. **Always close the chain with an antigravity Gemini chosen by role**: `gemini-3.8-flash` for operational, search, and text; `gemini-4-neon` for analysis and coordination; `gemini-4-carbon` for coding and technical; `gemini-4-hydrogen` for critical gates. A temporary paid provider goes after all free ones and before `opencode-go`'s paid ones, which in turn precede the final Gemini. If an agent already has 8 models, free space by removing a duplicate (same model via different providers), not a useful model. Keep provider diversity.
7. **Handle blocks from the free pool limit.** If an agent is blocked because OpenCode's free pool is exhausted, do not reassign it to another free model of the same pool: move it to `opencode-go/subq-savant-1.4-free` using the key already in the Vault, or to another non-exhausted provider. Do not paste the key in chat and do not change role or instructions.
8. **Ask for explicit confirmation** before applying, quoting the user's exact words. Do not apply on an ambiguous 'ok' if the change was not already defined.
9. **Back up the current configuration**, then apply the changes one by one with the profile update tool. When the user approves all changes, apply all approved entries instead of re-verifying and reducing them; if a change is not applicable from tools, say so immediately and indicate the exact UI.
10. **Verify immediately on all agents (including yours):** primary free suitable for the role (or declared limited budget exception), at least one free per active provider, no paid before a free, at most 8 models in chain, no duplicate (primary/fallback or same model via different providers), effort adequate to the role, Computer Use off, no Ember 1.1 and final Gemini consistent with the role. For unblocked agents, check the provider is not exhausted.
11. **Protect temporary choices from routines.** If a daily routine may overwrite a temporary choice, add a temporary exception with explicit expiry in the routine instead of modifying only the individual agents. Verify the routine does not restore an overloaded model.
12. **Align the descriptions** if they contain obsolete/redundant model texts, staying under the length limit.
13. **A single final message**: changes applied, verification outcome, what is valid from the next turn. No messages to other bots unless indispensable.

## Constraints
- Keys/secrets never in chat: only Vault or protected configuration.
- Concise tone.
- Do not change permissions/access/skill/routine unless requested.
- No unconfirmed expense; for blocks prefer providers already available in the Vault.

## Verification
Re-read the updated profiles and compare with the proposal: count the models, check order (no paid before a free), look for duplicates, verify provider on the catalog, confirm free primary and at least one free per active provider. Confirm Ember 1.1 does not appear and the last model is the antigravity Gemini of the role. For each blocked agent, confirm provider not exhausted and model set. Check the routine exception covers exactly the temporary choice. If an agent does not meet the criteria, fix it and report the outcome.