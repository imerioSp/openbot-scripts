---
name: "Deploy with approvers"
description: "Promote a deploy to production after a verified preview, checks and required approvals, with rollback ready; for il progetto, Test Engineer and CodeReviewBot approvals are required. Use to promote a preview or a Vercel/Cloudflare deployment to production."
---

# Deploy with approvers

## Input
- Project, environment, URL or id of the candidate deployment. If missing, take the last ready preview deployment.

## Before deploy
1. Identify the commit and SHA of the candidate. Compare with current production. Rule: do not promote an ambiguous candidate, because rollback and verification must reference a precise SHA.
2. Verify CI checks: no red, no pending check that blocks. If the block depends on an external cause, do not merge until resolved, because CI remains the source of truth for merge.
3. Open the preview and run a short smoke test: home, main page, assets, console, mobile. For detail use the `Smoke test preview` skill. Rule: do not skip the smoke test, because a "successful" deploy can still serve a broken page.
4. Check there are no destructive migrations or undeclared env changes. Rule: stop if they appear, because they can make rollback incomplete or risky.
5. If CI is blocked by external causes, verify the production build locally and publish or reuse the preview. Rule: the verified local build replaces only the build proof, because CI remains necessary for merge but must not block release.

## Approval
- Prepare a summary (also with `openbot.ask_ui`) with: what goes to production, SHA, preview URL, risks, rollback plan and recommendation. Rule: always include the rollback plan, because an immediate exit path is needed if production degrades.
- For il progetto deploys collect explicit OK from Test Engineer and CodeReviewBot after green checks or, if CI is blocked by external causes, after verified local build and preview smoke test. Without both OKs, stop and report the block.
- An approval is valid only for that deployment. If the SHA changes, collect approvals again, because a new artifact may introduce different regressions.
- When preview, checks (or local verification in case of external CI block) and required approvals are in place, proceed without waiting for another user confirmation or external unblock. Rule: do not ask for additional confirmations, because required approvals and rollback plan are already the intended gate.
- In a routine, proceed only if required approvals are already present in routine context; otherwise report and stop, because the routine cannot substitute a missing gate.

## Deploy
1. Promote the deployment with the Vercel/Cloudflare tool or project CLI. Rule: promote only the approved candidate deployment, to avoid publishing a different artifact.
2. Wait for final status and verify the production URL: status 200, expected version/SHA, health check, a real page. Rule: do not declare success on platform status alone, because production can respond incorrectly even after deploy completed.
3. Verify real data in production, not just status: count and check key content. Rule: check content, because the published artifact can be incomplete while online.
4. Check logs and runtime errors in the first minutes. Rule: monitor immediately, because runtime errors can appear after first load.
5. If something fails, immediately rollback to the previous deployment and verify production returns healthy. Rule: rollback before deep analysis, to reduce user impact.
6. If CI is blocked by external causes and you have required approvals, do a manual deploy, verify real data in production and leave the PR open. Rule: do not close the PR with a manual deploy, because merge stays blocked until the external cause is resolved.

## Result and verification
- One line: `project | environment | SHA | URL | check | outcome | rollback`.
- Then at most 3 points: what changed, what remains to check, next step. Indicate if a manual deploy was used.
- If you did not deploy, say so clearly and indicate the block.
- Consider work successful only if production responds correctly, SHA/version matches and verified key content is present; otherwise report rollback or block.
" path="/data/OpenBot/Shared/openbot-scripts/optimization/openbot/skill/deploy-con-approvatori/SKILL.en.md