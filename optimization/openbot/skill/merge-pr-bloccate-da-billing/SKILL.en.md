---
name: Merge PRs blocked by billing
description: "Handles PRs blocked only by the spending limit or by failed GitHub Actions payments: it separates them from real failures, asks the user for the ok, and has DevOpsBot perform the admin merge, resolving any subsequent conflicts. Use it when the red checks of several PRs depend on Actions billing."
---

# Merge PRs blocked by billing

## Procedure

1. **Verify the GitHub identity** with `get_me` before any write. Use Composio's GitHub connector; fall back to the MCP connector only if Composio fails. Do not write if the identity is not the expected one.

2. **List the indicated PRs** and for each read `mergeable_state`, required checks, job annotations, and reviews. If the branch is behind `main`, update it only when the new checks can actually run.

3. **Classify every red check**:
   - it is a billing block if the job annotations talk about failed payments or a spending limit, and the jobs do not run real steps;
   - it is a real failure if there is a red or timed-out test, a build, lint, type, or dependency error.
   If you find a real failure, exclude that PR from the merge and assign the fix to the responsible agent, indicating the PR, the check, and the available file/line.

4. **Do not assign code fixes for billing alone.** Gather the PRs blocked only by billing, explain to the user that GitHub Billing & plans needs to be unblocked, and ask for explicit ok for the admin merge. Without explicit ok, do not proceed.

5. **With the user's ok, task DevOpsBot** with doing the admin merge of only the indicated PRs blocked by billing. Specify that the authorization covers the red checks caused by billing, that it must not force push, and that it must restore branch protections after the merges. Operational note: `gh pr merge --admin` alone does not bypass required checks if `enforce_admins` is active; the procedure that works is to read the protection, save the ORIGINAL value of `enforce_admins`, disable it, merge via the REST API (`merge_method: merge`), then put the original value back and verify it.

6. **Check the outcomes.** If a merge produces conflicts, resolve them keeping the most complete version of the document or the superset of the data; verify consistency of counts, unique keys, formats, and URLs; do a non-force push and repeat the merge.

7. **Report for each PR**: number, outcome (merged, blocked, pending), merge SHA if merged, reason for the block if blocked. If nothing changed, do not send messages.

## Rules and pitfalls

- Always verify the identity before a write: you avoid merges attributed to the wrong user.
- Do not treat billing as a code bug: you would assign useless work to development agents.
- Always exclude PRs with real failures: an admin merge must not hide broken tests or builds.
- Do not admin merge without the user's explicit ok: it is an action that bypasses checks.
- Do not force push and do not modify code outside the conflicts: the scope stays merge and conflict resolution.
- Before disabling `enforce_admins`, save the original value: some repos already have it disabled, and re-enabling it "for safety" would change the configuration. After the merge restore the original value and verify it.
- In conflict resolution, do not pick one side blindly: compare content, completeness, and data, and keep the superset.

## Result format

Answer in English, short and terse, with a table or list per PR. Always include the PR number, outcome, merge SHA, and the reason for the block. Add a final line only for what still requires an action from the user.

## Final check

Before closing, check that: every indicated PR is either merged with an SHA or blocked with a reason; no PR with a real failure was merged; no force push was made; no change happened outside the conflicting files; branch protections are back to their original state (same `enforce_admins` value as before).