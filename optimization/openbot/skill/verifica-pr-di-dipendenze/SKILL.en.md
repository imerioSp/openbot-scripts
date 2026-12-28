---
name: verify-dependency-prs
description: Before saying a dependency PR is mergeable, check that title and diff are consistent, that the lockfile matches, that the new version is compatible with the packages using it, that it introduces no known advisories and that real tests pass. Use when approving or reviewing a package update.
---

# Dependency PR verification

## Expected outcome
A motivated yes or no on the PR, based on the real diff and on tests run, not on the title.

## Procedure
1. Read title, description and diff: the package and version declared in the title must be the same ones that change in the diff and in the lockfile.
2. Look for undeclared updates: other packages, scripts, pins or generated files touched together with the dependency.
3. Verify compatibility with users of the package: check dependents' constraints (`pip check`, `npm ls <pkg>`, `poetry show --tree` or equivalent), declared peer ranges (e.g. `typescript-eslint` requires `typescript <6.1.0`) and release notes for breaking changes. A violated peer range can silently drop a plugin from the lockfile: check also what is REMOVED, not only what is added.
4. Check known advisories for old and new versions (e.g. OSV, `npm audit`, `pip-audit`): a bump that closes a vulnerability is an extra reason to approve; one that introduces one is a blocker.
5. Run what the package touches: import, build, targeted tests and, if reasonable, the full suite.
6. If something is incompatible, report the exact constraint that blocks (package, required version, installed version) and the smallest alternative.
7. Give the ok only with a consistent dependency, satisfied constraints, no new advisory and green tests; otherwise no-ok with the reason.

## Constraints
- The PR title and description are not proof: diff, lockfile and tests count.
- Do not silently update other packages to make the PR pass.
- Report what could not be verified.

## Verification
The verdict cites the tests run, the constraint check and the advisory outcome, or the precise block found.
