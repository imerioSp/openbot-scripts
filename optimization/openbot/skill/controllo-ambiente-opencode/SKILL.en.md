---
name: opencode-environment-check
description: Runs a basic check of the OpenCode environment (Python, Node, npm,
  OpenCode and git versions, provider keys, available tools) without installing
  anything, then fixes minor issues such as missing aliases or a missing default
  model. Use it when you need to verify the state of the environment or resolve
  small configuration problems.
---

## Procedure

1. **Collect the versions**: run `python3 --version`, `node --version`, `npm --version`, `opencode --version`, `git --version` and note platform and architecture.
   - Rule: check `command -v python` separately; if it is missing but `python3` exists, record only the missing alias, not a Python problem.
2. **Check the provider keys**: read `opencode.json` and verify that every configured provider has its key present, without printing it.
   - Rule: an empty `opencode auth list` is not a failure if the keys are in the configuration file.
3. **Verify the models**: for openrouter and groq do not trust the lists in the file, because the models come from the dynamic catalog; confirm each provider with a real call.
4. **List the available tools**: harness tools and active MCP servers; flag those expected but missing.
5. **Check resources**: disk space and available RAM, only if requested or useful to explain a problem.
6. **Summarize**: briefly list the problems found, distinguishing blocking and minor ones; in verification-only mode do not change anything.

## If you must fix things

7. **Explain first**: one line on what you will change; do not touch data or files without need.
8. **Backup**: copy `opencode.json` to a `.bak` file before every change.
9. **`python` alias**: if it is missing and `python3` exists, create it (e.g. symlink in a PATH directory) instead of installing another Python.
10. **Default model**: set the chosen model in `opencode.json`, then run an OpenCode startup test.
11. **Confirm the providers**: redo a real call; if the provider responds, do not authenticate again.
12. **Summarize the resolved points**, one per line, with what was broken and how you verified it.

## Expected result

- Format: a short list in English with versions, providers, and tools; then the problems; then, after the fixes, the resolved points.
- Verification: `python --version` responds, OpenCode starts with the default model, every provider has responded to a real call.
- Do not show or move keys or secrets.