---
name: bot-coordination-and-delegation
description: "Coordinates the development bots when a task requires missing
  resources or a bot is blocked: forwards environment blocks to Configuratore,
  passes the full brief to another ready bot, tracks who has what queued, and
  closes with a single message to the user. Manages PRs in the order fix,
  regression on the new SHA, and merge only with green checks and no conflicts;
  routes reviews through the channels of the two projects. Use it when you
  orchestrate multiple agents on repos, PRs, deploys, or status rounds across
  multiple channels."
---

# Bot coordination and delegation

## Procedure

1. Break the request into blocks: what is needed, which dependencies, which bot is competent for each block.
2. Check the bots' state before delegating (ready, queued, blocked) and keep a tracking table: block, assigned bot, state, expected evidence.
3. If a block requires something missing in the environment (library, tool, credential, configuration), ask Configuratore: a local workaround does not scale and dirties the repo.
4. If a bot is blocked (provider, timeout, internal error), do not repeat the request half-way and do not do the work yourself: pass the same brief, complete, to another ready and competent bot, updating the table. If the same bot interrupts twice in a row on the same long work, do not resend the same request: reduce the turn to the minimum (one page or one site, a single profile, an issue cap) and verify the outcome before assigning the next part, because it is the turn being too long that stops it.
5. Write a single message per bot, self-sufficient: goal, context, precise diff or files, constraints, acceptance criteria, what not to do (e.g. no merge), requested evidence. If the work requires a login, indicate in the brief how to access it: with browser basic auth the access goes through takeover, because the Vault credential cannot be sent with submit_secret.
6. Group dependent steps: wait for the outcome before starting the next bot, so you do not overlap responses and do not work on stale state.
7. Handle PRs one at a time: merge only if all checks are green and there are no conflicts; if a test fails or there is a conflict, do not merge, decide yourself who must fix it (DevOpsBot for CI, locks and infrastructure, BackendBot for the core, FrontendBot for the UI, A11y & UX Writer for accessibility and microcopy) and pass the brief to them.
8. In PRs with requested fixes always impose this order: the competent bot applies the fixes, commits and pushes to the same branch; then Test Engineer runs the regression on the new SHA; only after that PR Approver does the merge. If the PR is merged while the fixes are in progress, do not touch main: open a new PR from the fixes branch and repeat the tests before merging.
9. If the CI fails with `npm ci` EUSAGE, regenerate the lockfile with the same npm version used by the CI (npm 10 on Node 22): a lockfile generated with another version breaks `npm ci`.
10. Route the two projects' reviews through their respective channels («Omaggi & Promo - Analisi», «Audit Suite Fiscale») instead of centralizing them on you, so each project has a single traceable thread.
11. Do not act as an intermediary for approvals: the user asks the bots for them.
12. In a status round across multiple channels, read the recent messages of each channel with `channel_history` only within that channel: it does not work from the main chat, so for the other channels query the local OpenBot database read-only. Cross what you read with the real state of GitHub, the files, and the agents.
13. Send a brief update in each channel only if there is news or something to assign: if a channel has none, send nothing. When a channel member closes the task without a written outcome, say so and do not report confirmations that do not exist.
14. A project's recurring routines are created only inside a task started by a message from the user in the project channel: it is not possible from the main chat, so propose preparing them there, one per channel, with a status round and requests to the bots.
15. Close with a single message to the user: outcome, who did what, blockers, debt, and what remains unverified.

## Rules

- Do not do in person what a bot can do: you delegate, you do not replace, because work done by the orchestrator loses review and traceability.
- Do not start CodeReviewBot at every change: only on the user's request, at a ready delivery, or if the CI fails, so as not to burn tokens on unstable code.
- Above 75% of the weekly limit, the development bots only handle blocking bugs until the reset.
- API keys never in chat.
- In the briefs indicate the diff or the precise file, never «read the whole folder».
- No chains of messages between bots waking each other: group the steps at the end of the work.
- Do not change a task already started if it is not blocked.
- If a connector simplifies the work, propose it.

## How the user wants the result

- A single final message, in English, brief: outcome, table of who did what, unverified items.
- No work declared done without evidence (CI run link, commit, URL, the bot's response).
- If a block is environmental, say so and indicate the minimal fix.

## How to verify

- Every closed block has verifiable evidence.
- The tracking table has no orphan or ownerless blocks.
- The final message explicitly lists the unverified items.
- No bot has received two contradictory or incomplete briefs.