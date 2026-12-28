# Template: CLI script reuse

## Before working
1. Search in the shared scripts repository if there is already a command for the task.
2. Read the script's `--help` instead of guessing options.
3. If only one parameter is missing, extend the existing script instead of creating a new one.

## During
- Prefer `--json` or `--format json` when available.
- Use `--dry-run` before external actions or modifications.
- Read keys and tokens only from environment variables.
- Do not hardcode paths of a single project inside the script.

## After
- Verify output before using it.
- If you created or extended a reusable script, add a test and a line in the README.
- Do not version heavy outputs, temporary files or secrets.
