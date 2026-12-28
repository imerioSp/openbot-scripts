---
name: Open source repo adoption
description: "Evaluate, test and adopt open source repositories for OpenBot agents: check license and requirements, install in user space, test on real cases, assign a score and a decision, then coordinate fork, adaptation, MCP registration, agent rule updates and a final second review."
---

# Open source repo adoption

Use this skill when one or more open source repos must be evaluated for OpenBot agents and a decision made to adopt, test or discard them.

## Basic rules
- Do not modify agents, profiles or shared configurations without the user's explicit OK.
- Risky actions (post, delete, spend, irreversible changes) only with approval.
- Installations only in user space: on this server there is no sudo/root.
- No private data beyond what is needed; never keys or secrets in chat or reports.

## Procedure

1. **Collect candidates and purpose.** List the proposed repos and, for each, the real use case of the agents (who uses it, which process improves). If the use case is missing, ask before testing: testing without a real need wastes work.

2. **Inspect the repo.** Read README and usage, license, last commit and activity, dependencies (Python/Node, ML models, paid APIs), presence of tests. If the license is not declared, suspend and do not reuse the code: without a license you have no reuse rights.

3. **Evaluate license and usage implications.** Check permissions, obligations (attribution, copyleft), commercial use and the separate license of models, weights and returned data: the code license does not cover data or model weights. For TTS/ML verify the license of the engine and of the voice.

4. **Verify requirements and install in user space.** Use dedicated environments (micromamba/uv/venv) and wrappers in `~/.local/bin`, without touching shared environments. If installations belong to the Configurator agent, forward the precise request (packages, version, path). Confirm with import and version.

5. **Test on real agent cases, not demos.** Use realistic input and measure quality, time, errors and edge cases; save commands and output as evidence. Repeat on at least two modes or different inputs to distinguish an environment limit from a tool bug, and compare with the tool currently in use. If a test does not start due to a missing dependency, do not declare it failed: report the block, ask for installation and resume when the environment is ready.

6. **Give a 1-5 score and decision.** Choose ADOPT / TEST / DISCARD with a one-line reason. Reference: 5 = ready and better than current tool; 4 = useful, adoptable with usage rules; 3 = promising but not replaceable; 2 = poor; 1 = useless. No score without the test supporting it.

7. **Dispatch the activities** for TEST/ADOPT to the competent agents (who tests, who evaluates in processes, who inspects the license) and track replies. Send one complete message per bot, no chains or repetitions.

8. **Fork if the repo stays.** Create the fork in a shared folder keeping original license, copyright and NOTICE; do not publish to public repos or registries without OK. Removing attribution violates the license.

9. **Adapt defaults and output to our agents.** Italian language, compact output, clear tool descriptions, handling of partial results, cache and backoff on rate limits. Add a test for every change.

10. **Register the MCP server only with explicit user OK.** Prefer stdio if there is no service keeping an HTTP server alive after a restart. After registration verify it is ready and which tools it exposes. Note that a global server must be assigned to individual agents in Marketplace > Apps: that is a manual user step.

11. **Update the rules of the affected agents** with correct usage (when to use it, commands, limits, what to verify), only after OK for shared configurations. Do not touch unaffected agents.

12. **Second complete review.** Have CodeReviewBot do it on the final version, not the first, and report the outcomes.

13. **Close with a consolidated report.**

## How the result should be
- Report in Italian with: table `repo | score | decision | reason | real verification`; what was asked to be tested and to whom; what works and what does not; adaptation proposals with estimated cost; blockers and what is expected from the user.
- Short and concrete: commands, key output, times. No secrets, no personal data.

## How to verify
- Every table row has at least one test or attached evidence.
- Every ADOPT has a fork with license maintained, rules updated and second review.
- Every TEST indicates the blocker and who unblocks it.
- Every DISCARD has a reason (missing license, quality, uselessness).
- No shared configuration modified without declared OK.