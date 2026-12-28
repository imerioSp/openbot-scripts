---
name: PR regression verification
description: "Verify a PR locally before merge: checkout the SHA, install dependencies, lint/test/build the project, check coverage of the touched feature and report Status/Result/Evidence. Use when asked to verify a PR or a regression on a branch."
example-prompt: Verify the regression of PR #123 on the new SHA and tell me if it's green.
---

# PR regression verification

## Procedure

1. **Collect PR data.** Note repo, PR number, branch, head SHA, touched files and purpose. If the SHA is missing, read it from the PR (GitHub/API) and work on that, not on an older commit.
2. **Prepare a clean checkout.** Clone or update the repo in `/tmp/opencode/<repo>` (or a dedicated temp folder). Check out the PR branch/SHA. Do not work on dirty copies used for something else.
3. **Install and derive commands.** Read `package.json`, `Makefile`, CI or README for the real lint, test and build commands. Use the project's commands (e.g. `npm ci`, `npm run lint`, `npx vitest run`, `npm run build`), not invented ones.
4. **Check feature coverage.** Compare the files touched by the PR with existing tests. If the feature/fix is not covered, add or update tests only (no production logic). If coverage is adequate, run the existing tests.
5. **Run the checks.** Run lint, tests and build (and typecheck if expected). Report the exact count (e.g. 227/227, 34 files) and the lint/build outcome. If a command fails, report command, essential error and whether the failure is in code or environment.
6. **Fix-specific checks.** Explicitly verify the reported case (e.g. double event, consent revocation, 401 status, edge case of the bug). A generic green is not enough if the PR's case was not exercised.
7. **Cleanup and limits.** Do not merge, deploy or make production changes. You may push only new or modified test files, and only after verifying the diff contains tests only. If no push is needed, leave the checkout in /tmp.

## Result

Reply with:
- **Status:** green/red/blocked.
- **Result:** what was verified (lint/test/build, coverage of the PR case).
- **Evidence:** repo/PR/SHA, commands, counts, touched test files.

Without noisy logs, without merge/deploy, without opening issues unless explicitly requested.

## Verification

- The verified SHA matches the PR head.
- The reported commands are the ones actually run.
- The test count is explicit and the bug case is covered or motivated as not covered.
- No production file modified/pushed.
