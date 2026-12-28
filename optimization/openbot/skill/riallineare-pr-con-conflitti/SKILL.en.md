---
name: Realign PR with conflicts
description: "Realigns a pull request in conflict with main: merge main into the branch, resolve code, documentation and lockfile, regenerate the PDF baseline and fully re-verify before pushing again. Use it when a PR has mergeable_state dirty, checks do not start due to conflicts, or the branch has fallen behind."
---

# Realign PR with conflicts

## Goal

Bring a PR in conflict to a mergeable state: branch aligned to `main`, conflicts resolved without losing work, checks green on the updated head.

## Workflow

1. **Real state before touching anything**
   - Read the PR (number, head, base, `mergeable_state`) and the required checks.
   - `git fetch origin` and check how many commits behind it is: `git log --oneline HEAD..origin/main`.
   - If the branch is already behind main but without conflicts, do the branch update from UI/API first and skip to verification.

2. **Prepare a clean clone**
   - Work on a clone of the repo, not on workspace folders.
   - `git checkout <branch>` and `git merge origin/main` (do not rebase shared branches already opened in PRs, unless explicitly requested: rebase requires force push).

3. **Resolve one conflict at a time**
   - Code: understand the intent of both sides (`git log`/blame on the blocks) and keep the semantics, not just the syntax. If main has renamed something, converge on main's name and update the call sites.
   - Documentation and text: keep both additions if they do not contradict.
   - Lockfile and generated files: do not resolve them by hand. Regenerate them with the repo's package manager and verify the diff touches only the lockfile.
   - If a file is binary or generated (PDF baseline, snapshot): regenerate it with the repo's script, do not merge the binary.

4. **Full re-verification**
   - Lint, typecheck, unit, build locally.
   - Integration/E2E tests the repo requires.
   - Regenerate the PDF baseline/snapshot if a dedicated script exists and check the diff: it must contain only the expected changes.
   - Repeat the checks the mandatory CI runs, so the PR does not turn red again.

5. **Push and wait**
   - Normal push (`git push`), without force push unless authorized.
   - Wait for the new checks on the updated head: mandatory checks apply to the updated merge commit, not the old one.
   - Update the PR/the owner with: PR, resolved conflicts, files touched, check outcome.

## Rules

- Never force push, never merge or close the PR without explicit ok from the owner.
- If the conflict is on logic you do not know, stop, report the files and ask the code owner: a clear block is better than an invented resolution.
- Report: PR number, outcome, sha, reason for the block if it stays blocked.

## Success verification

The PR is `mergeable`, the mandatory checks are green on the latest head, and the diff against main contains only the intended work.