---
name: "Fix Dependabot PR CI"
description: "Fix red CI on a Dependabot PR (npm audit, conflicts with main, wrong branch) always working on the PR's head branch, with minimal fixes, no breaking downgrades and local verification before push."
---

## Procedure

1. Inspect PR before touching anything: `gh pr view <n> --json headRefName,mergeable,mergeable_state,statusCheckRollup` and `gh pr diff <n>`. Work only on PR head branch: a fix on a new branch does not update the PR.
2. Check out head branch with `gh pr checkout <n>`.
3. Identify the red step (check or job log). If audit, reproduce with `npm audit --audit-level=high`.
4. Before fixing an advisory, verify if it already exists on main (`git fetch origin main`, then audit on main). If yes, say so explicitly and fix anyway on PR branch.
5. For a transitive dependency advisory, add in `package.json` an `overrides` of the vulnerable dependency to a patched version of same major, then regenerate lockfile with `npm install`. Do not accept breaking downgrade proposed by npm; if override incompatible, explain what breaks instead of applying.
6. If branch is in conflict (`mergeable_state` DIRTY), run `git merge origin/main`: never rebase or force push. Resolve conflicts favoring main's versions and regenerate lockfile with `npm install`.
7. Verify locally on branch before push: `npm ci`, `npm audit --audit-level=high`, lint, build, tests.
8. Check commit message truly describes diff; if not, align it.
9. Push fast-forward to head branch (`git push origin HEAD:<head-branch>`), no force, and let CI run.

## Expected result
- A single fast-forward push on PR head branch, no force push, no parallel branch.
- Minimal sustainable fix: patched override instead of breaking downgrade.
- Concise Italian final reply: cause, fix applied, local verifications, commit and branch, CI status, what remains for merger.
- No deploy without explicit ok.

## How to verify
- `gh pr view <n> --json headRefName,mergeable,statusCheckRollup` shows correct head, PR mergeable and checks green.
- `npm audit --audit-level=high` exits clean; `npm ci`, lint, build and tests green locally.
" path="/data/OpenBot/Shared/openbot-scripts/optimization/openbot/skill/fix-ci-di-pr-dependabot/SKILL.en.md