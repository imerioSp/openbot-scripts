---
name: Audit OpenBot workflow
description: "Runs the OpenBot workflow audit: inventories active workflows,
  identifies long chains, non-propagated guards, output channels no longer
  active, and irreversible actions without approval, and proposes splits,
  merges, removals or new routines. Use it when you need to verify and
  optimize OpenBot workflows, also as a periodic audit."
---

# Audit OpenBot workflow

## Before starting
- List active workflows reading for each one title, description, instructions, steps, trigger and output.
- For each workflow retrieve recent runs and their outcome.
- Verify that every output channel still exists and is active: an archived channel makes the run fail even if the work succeeded.
- Retrieve up-to-date OpenBot guidelines (GitHub repo, Discord, official docs). Cite only what you have verified; if a source is unreachable, declare it and do not invent.

## Inventory
- Build a table: workflow, frequency, agent steps (serial/parallel), output, last run, verdict.
- Compute where the cost concentrates: a few workflows with many steps are worth more than title tweaks.
- Flag workflows with no recorded runs: you do not know if they work, declare it instead of assuming.

## Analysis of each workflow
1. Count the steps in series. Split long chains: a failed step stops all downstream nodes and there is no automatic retry.
2. Verify propagation of "no work" guards. Each step only sees the output of the previous step, so the guard does not propagate on its own: put a conditional branch right after the pre-check that closes the flow with a short message when there is no work.
3. Check the tools used. `routine_no_update` and `routine_report_failure` are only valid in routines: in a workflow use `[[no-update]]` to stay silent and write the outcome in the report.
4. Identify irreversible actions (merge, deletions, deploy). Put an approval node before each one and unify the policy: if one workflow asks for approval and another does not, align.
5. Look for fixed contexts that age (reference numbers, past states). Replace them with reading the current state.
6. Look for redundancies: duplicated areas between workflows, duplicate issues from parallel steps. Merge or reduce the areas and have the summary step close or merge the duplicates.
7. Check time conflicts: space out nearby runs and move anchors if two jobs start a few minutes apart.
8. Assess new workflows or routines only if they cover a real gap; no extra check routines.
9. Review title, description, instructions and steps: clarify vague or ambiguous titles; reduce repeated or contradictory instructions without rewriting what works.

## Decisions
- Split if the chain is long and the steps are independent.
- Merge if two workflows do the same work or overlap.
- Remove only if the work is already covered and no output depends on that workflow; in case of doubt ask.
- Apply improvements without waiting for confirmation, except spending, sends to people, access or irreversible actions: for these ask confirmation with the exact user words.
- A routine cannot modify workflows: if the request comes from a routine or the changes must be applied by someone else, do not apply them yourself.

## Output
- If there is nothing new or relevant, do not send any message.
- If you applied the changes: a single message with summary at the top, inventory table, problems that matter, applied changes. Describe each change with a measurable effect (steps saved, tokens, more robust runs), not with generic judgments. Declare what you did not verify (e.g. a conditional branch not yet run) and when you will see it. Close with the next useful deadline (next run or next audit) without promising tests you did not do.
- If the changes must be applied by someone else: the result is only the message ready to paste to that person. For each change indicate what to change, where (workflow/node/routine), what to keep the same, and ask for a confirmation when done (element name and updated revision/state). Include for each change the expected measurable effect. Do not add other text outside the message.

## Final verification
- Re-read each modified workflow: trigger, step order, output, guards.
- Confirm that output channels are active and that approvals precede irreversible actions.
- Confirm that no routine tools or fixed numbers remain.
- If you sent the full report, confirm it includes the next useful deadline and verification limits.