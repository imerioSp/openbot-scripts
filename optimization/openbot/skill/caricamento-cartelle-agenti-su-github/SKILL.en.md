---
name: Uploading agent folders to GitHub
description: "Uploads agent script folders to GitHub safely:
  checks secrets and git tracking before commit and push."
---

# Uploading agent folders to GitHub

## Procedure

1. **Inspect every folder and file to add** (`find <repo>/... -type f | head -100; echo ---; ls -la <repo>`): look for real secrets (`.env*`, `client_secret*.json`, `*secrets*.json`, `*token*.json`, `*embeddings*.json`, OAuth keys, account IDs) and personal data even in large JSON sidecars.
   - Rule: check every folder and file for real secrets first — a committed secret stays in the repo history even after removal.
2. **Verify that ignore rules cover all sensitive files**: update `.gitignore` locally (e.g. `client_secret*.json`, `*embeddings*.json`, added to `.env*`, `*secrets*.json`, `*token*.json`) without ever committing sensitive files.
3. **Check what is already tracked** (`git ls-files`, `git status`): files with secrets may have been tracked by previous commits and ignore rules do not exclude them retroactively.
   - Rule: always check what is tracked before committing and pushing — an already tracked file escapes ignore rules.
4. **Remove sensitive files from tracking** (`git rm --cached <file>`) before committing and pushing, keeping them only locally and **without deleting them from disk**.
   - Rule: `--cached` removes only from the index; without it you would delete data that must stay local.
5. **Add the safe folders** (only `SKILL.md` + `.py` scripts, no hardcoded secrets in scripts): `git add <folders>`, commit per logical group (ignore, folders, removals), push to the indicated branch.
   - Rule: separate commits for security changes, additions and removals — makes the history verifiable.
6. **Do not commit without explicit user request** on shared repos: prepare local changes, explain which folders are generic/safe, and wait for the yes.
   - Rule: on shared repos committing requires explicit authorization — avoid unagreed pushes.

## Result and verification

- Pushed commits containing only safe agent folders, with `.gitignore` covering sensitive patterns and secret files removed from tracking.
- Final check: `git ls-files | grep -E 'env|secret|token|embed'` shows no sensitive files tracked; sensitive files still exist locally (`ls` finds them) and are not deleted from disk; no hardcoded secrets in the added scripts.