---
name: Fix lint and repo permissions
description: Fixes lint errors (ruff, EXE001, mypy) on repos cloned with core.fileMode false, restoring executable bits via git index and applying minimal fixes. Use when CI reports non-executable scripts or repeated mypy warnings on an audit branch.
---

## Procedure

1. **Diagnosis**: run the linter/verifier on the branch (e.g., `ruff check`, mypy) and collect the complete list of problems. Group by category (EXE001, I001 import, formatting, mypy).
   - Rule: if CI reports dozens/hundreds of "not executable scripts", check `git config core.fileMode`: if false, executable bits were lost during clone and the issue is the index, not the code.

2. **Executable bits via index**: for each reported script run `git update-index --chmod=+x <file>` (or a `for` loop over files flagged by ruff/EXE001).
   - Rule: use `update-index --chmod=+x` not local `chmod +x`, because with `core.fileMode false` local chmod is not registered by git and CI would keep failing.

3. **Import and formatting**: apply automatic fixes (`ruff check --fix` for I001, then `ruff format`) and verify with clean `ruff check`.

4. **Minimal mypy fix**: for repeated warnings on generic points (e.g., optional attribute returned by stdlib API), apply the least invasive fix that resolves: an `assert` for narrowing, or explicit annotations on touched modules.
   - Rule: prefer `assert` narrowing over invasive changes (refactor, wrapper, custom types): the fix stays minimal, readable and reversible.

5. **Separate commits by category**: one commit for chmod+I001, one for format, one for mypy: facilitates review and revert.

6. **Attribute problems correctly**: before attributing problems to the branch, check if they also exist on `main` (run verifier on main or compare CI runs).
   - Rule: many lint errors are pre-existing on main and the branch only exposes them because it runs the verifier first: declaring this avoids blaming the branch incorrectly.

7. **Final verification**: run the verifier/CI on the branch until green; after merge check that CI on `main` is green.

8. **Report**: to the coordinator pass the list of commit hashes, fix category for each, verifier status and note on what was pre-existing on main.

## Expected result

- `ruff check` and mypy without errors; CI of PR green and CI on `main` green after merge.
- Minimal and categorized fixes, no unwanted refactoring.

## Check

- `git ls-files -s` shows mode `100755` on touched scripts.
- Rerun local verifier clean before push.
- PR CI and `main` CI after merge with success.