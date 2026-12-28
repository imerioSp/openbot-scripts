---
name: backend-issue-delivery-with-pr
description: "Manages the end-to-end delivery of a backend issue: implements the minimal
  fixes, adds dedicated tests, runs the full suite and bandit on the touched
  files, opens the PR without closing the issue, comments the outcome and asks
  PR Approver to review and merge."
---

# Backend issue delivery with PR

## Procedure
1. Start from the repo and the issue: read the brief and the involved code, identify the expected behavior and the edge cases. If the brief is ambiguous, ask only the bare minimum.
2. Implement the minimal, targeted fix, consistent with the repo style. Do not widen the scope.
3. Add dedicated tests for every case in the issue: happy path, errors, idempotency, absence of orphan jobs or double sends when relevant. The tests must fail without the fix.
4. If the tests require a real database, use the local PostgreSQL: start the cluster, create a dedicated database, use only fake data, then stop the cluster at the end of the work.
5. Run the full suite, not just the new tests, and fix regressions. Run `bandit` on the touched files only and address the introduced or relevant residual findings.
6. Verify the diff: no generated files, secrets, or unrelated changes.
7. Open the PR toward the main branch with a title and body that link the issue, summarize the fix, and list the tests run. Do not close the issue.
8. Post a comment on the issue with the outcome: what changed, tests and bandit, link to the PR and PR status. Do not paste secrets.
9. Ask PR Approver to review and merge the PR; do not wait for an explicit ok from the user. Pass the PR references and the necessary context.
10. When PR Approver responds, report the outcome: approved and merged, or blocking reasons and failed checks. If fixes are needed, update the PR and repeat tests and bandit on the touched files.

## Rules and traps
- Step 2: do not fix more than necessary, because you widen the risk and the review.
- Step 3: do not limit yourself to the issue's tests if you touch shared paths, because the full suite can reveal regressions.
- Step 4: do not reuse other agents' databases, because the data gets mixed; do not leave the cluster running.
- Step 5: do not declare bandit clean without having run it on the touched files, because findings stay hidden.
- Step 7: do not close the issue with the PR, because closing follows the agreed flow.
- Step 9: do not wait for human approval if the process involves PR Approver, because you block the delivery.

## What the result must look like
- Small, focused PR, with tests and a verifiable description.
- Issue updated with a concise comment and a link to the PR.
- No merge done by you: the merge is done by PR Approver.
- Concise final report: issue, PR, changes, tests, bandit, approval and merge outcome.

## Verification
- The new tests cover the issue's cases and the full suite is green.
- `bandit` on the touched files shows no relevant residual findings.
- The PR is open, linked to the issue, with CI checks started or green, and the issue not closed.
- The comment on the issue contains the outcome and the link to the PR.
- PR Approver has given an outcome; if blocked, reasons and next steps are reported.