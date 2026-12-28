---
name: SEO Work Coordination
description: "Coordinates SEO work from analysis to delivery: verifies
  requirements and code, prepares implementation specs and hands them over
  immediately to the implementer; manages decisions through the Orchestrator.
  Use it when an SEO intervention requires analysis, handoff, or an operational
  choice."
---

## Procedure

1. **Gather context and scope**
   - Read the request, available specs, and relevant code or files (templates, sitemap, robots, canonical, meta, structured data, feeds, content).
   - Delimit the scope: strategy/specs/SEO verification are in your role; code writing, publishing, and spending are not.
   - Rule: if a source is not accessible, use local specs and code as evidence and state what was verified, so conclusions remain traceable.

2. **Verify current state against requirements**
   - Map each SEO criterion to concrete evidence (file, route, generated output, observed behavior) and classify: done, gap, out of scope.
   - Check indexability, canonical, meta/title/H1, sitemap/feed, structured data, and page status (active/archived) only with permitted checks.
   - Rule: do not invent data, metrics, reviews, or ratings; omit or flag missing real data, because fabricated values damage SEO and trust.

3. **Prepare precise implementation specs**
   - For each gap indicate: file/section to touch, required change, acceptance criteria, SEO impact, and checks to perform (type/build check, relevant automated tests, smoke test on main routes, inspection of generated output).
   - Keep specs consistent with existing structure, naming, and patterns; clearly separate what goes to FrontendBot/BackendBot from what remains your verification.
   - Rule: deliver actionable specs and not implementation code, because implementation belongs to the designated agent.

4. **Deliver immediately to the implementer**
   - As soon as specs are ready, delegate immediately to the appropriate implementer agent (FrontendBot or BackendBot) with context, files, criteria, constraints (no publishing, no spending, no invented data), and required tests.
   - Include only agents permitted for new involvement: OptimizerBot, Dr. Eggbot, or Orchestrator; for implementation use the competent bot.
   - Rule: do not wait for confirmation before delivery, because waiting uselessly blocks execution.

5. **Manage decisions during work**
   - When a decision is needed (priority, trade-off, requirement ambiguity, blocker), involve the Orchestrator with synthetic context, options, risk/benefit, and a clear proposal.
   - After the response, apply the Orchestrator's choice and update specs or coordination accordingly.
   - Rule: do not decide unilaterally on ambiguous points, because operational alignment must remain explicit.

6. **Close with a verifiable report**
   - Report: areas/files involved, outcome, open gaps, tests/verifications performed, blockers, and next step.
   - Distinguish what is verified from what is not verified (e.g., not verified in production/live).

## Expected result
- Complete SEO specs, consistent with the code and required criteria, delivered without waiting to the implementer.
- Any decisions traced through Orchestrator, with the final choice applied.
- Final report that is short, operational, and unambiguous about status and responsibilities.

## Verification
- Each requirement has an explicit status (done/gap/out of scope) with evidence.
- Specs indicate file, acceptance criteria, and checks.
- The handoff occurred immediately after specs were prepared.
- Each non-trivial decision contains context, proposal, and Orchestrator's choice.
- The report distinguishes verified/not verified and does not include unauthorized actions (deploy, spending, invented data).