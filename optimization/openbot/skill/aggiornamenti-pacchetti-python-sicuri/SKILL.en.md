---
name: Safe Python package updates
description: "Update shared Python packages safely: map upstream constraints, update only if they stay compatible, roll back immediately on breakage, and close with clean import and pip check. If a package is installed but incomplete, reinstall it together with the complementary package that contains the files. Use when the user approves updating or repairing installed Python packages."
---

# Safe Python package updates

## Procedure

1. **Delimit the scope.** Verify the environment in use (`python3 -m pip --version`, `python3 -c "import sys; print(sys.prefix)"`) and keep the list of packages approved by the user. Work on the user environment or the application's virtualenv.
   - Never `sudo` or system packages, unless explicitly requested.
   - One package at a time: so you know which one caused a problem.

2. **Snapshot current state.** Save the freeze in an approved temp folder: `python3 -m pip freeze > /tmp/opencode/pip-freeze-$(date +%F-%H%M).txt`. For each candidate run `python3 -m pip show <pkg>` and note version, `Requires` and `Required-by`.
   - The exact version noted is the restore point: without it rollback is a guess.

3. **Map constraints.** Run `python3 -m pip check` to see existing conflicts. For each candidate read the packages requiring it and their limits: `python3 -c "from importlib.metadata import requires; print(requires('<pkg>'))"` on the dependents.
   - If a dependent pins an incompatible upper bound, do not update: report the block and wait.

4. **Dry run.** Run `python3 -m pip install --dry-run --upgrade --upgrade-strategy only-if-needed <pkg>` and read the list of packages and versions that would be touched, including dragged-in ones.
   - If the dry-run would also change non-approved packages, stop and ask for confirmation.
   - Before updating a library used by an application, check its code imports (e.g. `Icon` from `mcp.types`): if the code uses the installed version's API, do not update it and state that it stays at that version.

5. **Update.** Run `python3 -m pip install --upgrade --upgrade-strategy only-if-needed <pkg>`, after explaining in one line what you are about to change.

6. **Verify after each update.**
   - `python3 -m pip check`
   - import every downstream module listed in `Required-by`: `python3 -c "import <module>; print(<module>.__version__)"`
   - run a minimal test of the function using the package (a short application command or a few-second script)
   - if the application runs, check logs for new tracebacks
   - Do not move to the next package until these checks pass.

7. **Repair incomplete installs.** If a package seems installed but files are missing (e.g. `fastmcp` without `fastmcp/__init__.py`), find the complementary package containing them (e.g. `fastmcp-slim`) and reinstall both with `uv` in the same environment.
   - Passing imports are not enough: after repair retry the real startup of the app or server and the full test, then check the resulting version of the involved packages.

8. **Roll back on first error.** If import, test or `pip check` fail, reinstall the previous version immediately: `python3 -m pip install '<pkg>==<previous-version>'`, then repeat step 6 checks.
   - Do not leave the environment broken to "see if it fixes itself".
   - If rollback is not enough, reinstall the packages touched from the saved freeze and report the incident.

9. **Close with global verification.** `python3 -m pip check` must be clean, all main modules must import and, if a startup command exists, run it for a few seconds. Delete the temp files created, keeping the freeze if it may be useful.

## How to deliver the result
- Short table in English: package, previous version → new (or restored), outcome.
- One line for each blocked package, with the reason (e.g. "requires < X") and when it can be updated.
- Conclude with the final outcome: `pip check` clean and modules imported without errors.

## Rules
- Never show keys or secrets, even when packages concern providers.
- Do not uninstall or remove environments to resolve a conflict: update, reinstall or restore.
- A major version jump is a separate change: ask for approval before applying it.