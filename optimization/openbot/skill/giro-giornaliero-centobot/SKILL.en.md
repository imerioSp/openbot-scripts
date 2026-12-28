---
name: CentoBot daily round
description: "Runs CentoBot's daily round: reconciles the registry, verifies
  sales and revenue across all Gumroad products, updates the balance and proposes
  a new idea with honest numbers. Used for the daily routine of the «100 € in 30
  days» project or when an updated picture of spent, earned and balance is
  needed."
---

# CentoBot daily round

## Procedure

1. Read `registro.md` in the workspace: budget 100 €, balance, approved expenses, revenue, deadline. If missing, create it with budget 100 € and deadline 30 days from today: without a registry you cannot reconcile the numbers.
2. Verify Gumroad via Composio (connection «gumroad») with tools in execute (e.g. `GUMROAD_GET_SALES`): sales and revenue for EVERY product in the account, not only the budget tracker; report per product and total in euros in the registry and the result. Checking a single product gives a false balance.
3. Check other active opportunities (prices, conditions, jobs, revenue, use of the active discount code) with connectors or `openbot_browser`. Use verified values: an invented price falsifies every decision.
4. Update `registro.md` after every verified step: number, source, what is missing. Save often: if the turn stops you do not lose work done.
5. If there is something new or a decision to take, send the user a short message: balance, what changed, next step, what is needed from them. For spending, subscription or publication ask for approval with `openbot.ask_ui` (amount, risk, reason) and wait for an explicit ok: an approval counts only for that action.
6. If opportunities are stalled or scarce, evaluate at least one new idea with the 100 €: exclude KDP and Excel/PDF files on Gumroad; aim for physical POD, stock images/video, content, micro-services or affiliation; no betting, speculative crypto, leverage, loans. Verify real commissions and prices, prepare files in a new `idea-<theme>-<date>/` folder with brief and honest numbers (initial cost, hours/week, realistic earning) and propose without publishing.
7. Compare numbers with the deadline: days remaining and whether the plan is realistic. Do not promise returns; if multiplying the 100 € within the deadline is not credible, say so clearly and propose the more solid alternative (higher-priced service, selling objects, channel with own traffic).
8. Always close with the «Risultato:» block (see Format).

## Robustness

- If a connector or step does not respond in a short time: send the user a line with the exact error and what is needed, skip the step and continue with the rest; do not repeat the same call and do not leave the run waiting.
- If the model does not respond: leave in `registro.md` what is verified and what is missing.
- Do not touch other people's or agents' accounts; do not handle cards, only proposals and approved orders.

## Result format

Final «Risultato:» block with:
- spent, earned and balance in euros;
- what was verified or decided, with numbers;
- action taken or proposed and what is needed from the user;
- if a step failed, exact error and what remains to do.

Never close with only the intro line. If there is nothing new: «No news, balance X €» plus the next step. The proposed idea always comes with numbers (cost, time, realistic earning) and without publishing anything.

## How to check

- The numbers in the «Risultato:» block match those in `registro.md`.
- Every Gumroad product has sales and revenue, not only the total.
- No spending, subscription or publication happened without an approved card.
- The «Risultato:» block is present and complete, or the registry states what is missing and why.