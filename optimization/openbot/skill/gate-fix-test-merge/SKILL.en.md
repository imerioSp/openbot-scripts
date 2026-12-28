---
name: Gate fix, test, merge
description: "Enforces the order fix, test, review, merge on a pull request:
  no merge until the regression on the new commit is green and the positive review
  is published on the PR. Use it when coordinating review, fix, tests and merge
  of a PR, or when a PR was merged too early."
---

# Gate fix, test, merge

Goal: a PR reaches merge only after the fixes are in, the regression runs on the final commit and the positive review is published on the PR.

## The gate

1. **Fix**: all requested fixes are pushed. List the fix commits and who made them.
2. **Test**: CI and the regression run on the SHA of the last commit of the branch. A green run on an old commit does not count.
3. **Review**: the positive review is published on the PR on GitHub, not just reported in chat.
4. **Merge**: only if the green run is on that SHA, the review is on the PR and `mergeable_state` is `clean`. If someone pushed after, the gate reopens.
5. After merge: verify that main is green on the merge commit.

## Procedure

1. Open the PR and note the head SHA (`git rev-parse HEAD` or the PR page).
2. Compare the SHA with that of the last green CI run. If they do not match, wait or rerun.
3. If fixes are still in progress, block the merge and say it clearly: "merge waiting for fixes on <X>".
4. Assign each red test to the right owner, with the error and file.
5. Before asking for merge, check the PR: if the positive review exists only in chat, do not ask for approval and have it published on GitHub, because PR Approver cannot unlock what it does not see on the PR.
6. If the MCP account matches the PR author, GitHub blocks self-approval: publish the review as `COMMENT` and leave the formal `APPROVE` to PR Approver; if no approval can be recorded, use the admin bypass provided by the ruleset (decision A2) without stopping the gate, provided there are no negative reviews.
7. Ask for squash merge only with green CI and `mergeable_state=clean`; a non-clean state indicates conflicts or blocks, so stop and report the reason.
8. If the PR was already merged too early: do not reopen it, open a follow-up PR with the fix and cite the previous one.
9. Realign the branch to main before the last run, not after.

## Rules

- Never "merge then fix": merge is not an advancement step.
- Do not declare green without a run showing the right SHA.
- If the team conflicts over the merge, the project owner decides, not you.
- If CodeQL is red on a test that checks a URL, compare `urllib.parse.urlparse(url).hostname` instead of `"host" in url`, because the substring match triggers a high sanitization alert.

## Verification

- The green run reports the merged SHA.
- The positive review is visible on the PR on GitHub.
- `mergeable_state` is `clean` before merge.
- main stays green after merge.
- Report: PR, SHA, status of fix, tests, review and merge, owner of each block.