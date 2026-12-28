---
name: checklist-code-review
description: Checklist for code review of PR/diff (correctness, security, tests,
  readability) with a standard report without ambiguous lines and opening issues
  on findings. Use it when you need to review code or a pull request and when
  you need to approve or merge, distinguishing an unstable check from a real error.
---

# Code review checklist

## Objective
Find real bugs and risks, with minimal and concrete fix.

## Procedure
1. **Context**: what changes, risk area, files touched.
2. **Correctness**: edge cases, errors, null/empty, concurrency, regressions.
3. **Security**: untrusted input, authz, secret, injection, dependencies.
4. **Tests**: coverage of the new case/bug, fragile tests.
5. **Simplicity**: dead code, useless complexity, clear names.
6. **Fix SHA**: before declaring a PR ready or mergeable, compare the fix commit SHA with the PR head: a fix pushed to a new branch does not update the PR, so it must be brought to the right branch without force push and the new CI on that SHA must be awaited.
7. **Required checks**: before assigning to another agent the fix of a red mandatory check, verify whether it is unstable: rerun the failed job and, if it passes and `mergeable_state` is `clean`, approve and merge. An E2E test timeout is not by itself a PR error, because it can depend on the environment; if the rerun stays red, do not merge and assign the fix to the responsible agent indicating PR, check, test and line. If `Audit (high)` fails for a transitive package, check whether the vulnerability is already present on main: if yes, do not ask for a breaking downgrade, but an npm override at the next patch of the same major.
8. **Findings**: if the review finds anomalies, improvements or optimizations, always open an issue and notify Orchestratore with the link, without stopping at the report; if Linear refuses due to issue limit, open on Jira (`ispbot.atlassian.net`, project `MYP`) instead of deferring the opening.

## Output
- Findings list: `severity | file:line | issue | minimal fix`.
- Then: what is ok / what is missing to approve.

## Standard report for a PR
One line per PR, without placeholder:
`PR #<number> | <title> | state: <open/merged> | checks: <green/red/pending> | mergeable: <yes/no/conflict> | reviewed SHA: <sha> | action: <approved/merged/waiting/blocked> | reason or block`

Rules:
- Do not write "(correct below)" without an explicit correction in the same line.
- If you merge, report the merge SHA and the next check.
- If you do not merge, indicate in one line who must do what.
- Do not declare a check green without having read it.

## Verification
- Every finding points to a real line/file.
- No false alarm passed off as certainty.
- Every report line has consistent PR number, SHA and action.