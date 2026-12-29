# Contributing

Thanks for your interest. This is a small, open-source project maintained by one person, so please keep changes focused.

## How to contribute

1. Fork the repo and create a branch from `main`.
2. Keep commits small and focused; follow the existing style.
3. Run the checks before opening a PR:
   - `python -m py_compile $(git ls-files '*.py')`
   - `ruff check . && ruff format --check .`
   - `mypy --ignore-missing-imports .`
   - `python -m pytest -v`
4. Open a pull request against `main`. CI must be green; one approving review is required.

## Conventions

- Canonical Python scripts are the `.it.py` files; translations (`.en.py`, `.es.py`, `.fr.py`, `.de.py`, `.pt.py`) are aligned afterwards.
- CLI exit codes follow `docs/cli-conventions.md`: 0 on success (even empty result, with explicit count), non-zero only on real failure; never print empty stdout.
- No external runtime dependencies beyond the standard library unless discussed first.

## Code of Conduct

This project follows the Contributor Covenant Code of Conduct (see `CODE_OF_CONDUCT.md`).
