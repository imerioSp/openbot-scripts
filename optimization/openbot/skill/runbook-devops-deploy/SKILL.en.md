---
name: runbook-devops-deploy
description: Runbook for deploy, CI/CD, secrets and rollback of a web app,
  including domain/DNS connection, managing PRs with red CI, failed E2E,
  conflicts or open Jira/Linear issues, and merging approved PRs,
  even in admin when checks are red only for billing. Use it when you need
  to release, configure pipelines, connect a domain or restore a service.
---

# Runbook DevOps deploy

## Procedure
1. **Pre-flight**: repo/branch, green CI, variables/secrets present (never in plain text), backup if needed.
   - If a CI job is red, read the job log before hypothesizing the cause: the fix must start from the real error.
   - If the cause is the lockfile, regenerate `package-lock.json` with the same npm major used by CI (e.g. npm 10 on Node 22) and verify `npm ci --dry-run` with both the CI npm and the default npm, before pushing: a lock created with another major can pass locally and fail in CI.
2. **Branch, PR and merge**: align the branch to `main`; if the PR is in conflict, merge `origin/main` into the branch and do a normal push, never force push: you preserve the shared history. Resolve only the conflict, then run `actionlint` and wait for green checks before asking for the merge.
   - If the PR is `behind` and E2E is red, update the branch from `main`, reproduce the test locally and verify the exact header expectation (e.g. `noindex, nofollow`), then fix and report the new SHA with green checks: a wrong expectation fails E2E even when the code is correct.
   - If a CI check is red only on a desired gate step (e.g. a gate for a framework major change), do not weaken the audit: make the Audit step (high) blocking by removing `continue-on-error` and remove the now-redundant gate, with the minimal change to only the workflow and without touching application code. Commit on the PR branch (never force push) so the check reruns, verify the outcome and leave the merge to whoever opened the PR.
   - **Merge**: before merging, check that there are no open Jira or Linear issues on the PR: if there are, do not merge and ask Orchestratore to direct the fixes. After the fix, wait for the regression on the new SHA and verify the PR is `MERGEABLE`. With the explicit OK of Test Engineer and CodeReviewBot, merge the PR without waiting for further human OK (except the billing exception), but only after rebase or branch update from `main`, green CI and verification that the diff really contains the change described by the title. If the automatic merge fails, use the manual one. If a check is red for a real reason or the diff is inconsistent with the title, do not merge and ask to redo the PR.
   - **Billing exception**: if the PR is blocked only by red checks due to GitHub Actions billing (no real test/build/lint failure) and the user has given explicit OK for the admin merge, do the admin merge: read the `main` branch protection (e.g. `gh api repos/{owner}/{repo}/branches/main/protection`), save the original value of `enforce_admins`, disable it if active, merge via REST API (e.g. `gh api --method PUT repos/{owner}/{repo}/pulls/<n>/merge -f merge_method=<method>`) and then restore the original value reverifying it. `gh pr merge --admin` alone is not enough with `enforce_admins` active, and the GitHub MCP server may reject the merge for the red check: REST API with admin permissions works.
3. **Domain and DNS** (when connecting a new domain): first create the zone on Cloudflare, then have the registrar set the nameservers and wait for the `active` state before connecting the domain to the project.
   - Right after purchase the `.it` registry can give NXDOMAIN for a few hours: recheck NS/RDAP before blocking the work, because the registration may not have propagated yet.
   - If the domain is not registered, report what the user needs without buying it: purchase is the user's decision.
4. **Deploy**: exact steps (build, migrations, release); one change at a time.
   - If a data file used by the build (e.g. `data/contests.json`) is in `.gitignore`, the GitHub build does not see it and the deploy silently publishes the old snapshot: commit the file or generate it in CI and include it in the artifact.
   - Add a guard in the workflow: in production it fails if the export is missing (in preview only a warning) and if the `count` is not consistent, so no stale data is published.
   - Before promoting, verify locally the production build with the real file and the production header check.
5. **Verification**: healthcheck, logs, smoke test of the critical flow.
6. **Rollback**: how to return to the previous version, and when to do it.
7. **Post**: note what changed and where.

## Output
- Checklist executed with outcome per step.
- Repeatable commands/actions (without secrets).

## Verification
- Green CI before merge/deploy, except red checks only for billing with admin merge and explicit user OK.
- `npm ci --dry-run` ok with the CI npm and the default npm when the lockfile changes.
- Clean `actionlint` and green checks after conflict resolution.
- E2E reproduced locally and expected headers verified before reporting the new SHA.
- No open Jira/Linear issue on the PR before merge; with an open issue the merge stays blocked and the fix is directed to Orchestratore.
- After a fix, green regression on the new SHA and PR `MERGEABLE`.
- If automatic merge fails, manual merge executed and verified.
- Cloudflare zone `active` and NS/RDAP consistent before connecting the domain.
- Local production build with real data file and `check-headers` production OK before promoting.
- Workflow guard verified: missing export fails in production (warning in preview) and inconsistent `count` is an error.
- After an admin merge for billing, `enforce_admins` is restored to the original value and reverified.
- Rollback defined before touching production.
