---
name: GitHub PR merge fallback
description: "Merges a pull request when the GitHub integration returns 403, using
  REST APIs with a token taken from the Vault. Use it when automatic merge fails
  due to integration permissions on a PR with green CI."
---

# GitHub PR merge fallback

## When to use
- Automatic merge failed with `403 Resource not accessible by integration` on a PR with green CI.
- Do not use it to force a non-mergeable PR or one with red CI.

## Procedure
1. **Verify CI** (GitHub Actions/Vercel or other checks). Proceed only if all required checks are green and the PR is mergeable.
   - Red/in-progress CI or conflicts: stop and report (merging via API does not bypass checks).
2. **Try normal merge** via GitHub integration.
   - `403 Resource not accessible by integration` → go to fallback.
   - `405` not mergeable → check conflicts/check status, do not retry blindly.
3. **Token from the Vault** (secret manager), never from chat. Assign it to an environment variable (`$TOKEN`) and never print it (not in output, not in logs, not in the final message).
4. **Merge via REST** (method `merge` by default; use `squash` or `rebase` only if requested by the repo or user):
   ```bash
   curl -s -X PUT "https://api.github.com/repos/{owner}/{repo}/pulls/{n}/merge" \
     -H "Authorization: token $TOKEN" \
     -H "Accept: application/vnd.github+json" \
     -d '{"merge_method":"merge"}'
   ```
   - If an MCP tool is not in the catalog, load it first with `tool_search` and use the exact qualified name.
5. **Confirm**: read the JSON response (`merged: true` and `sha`). If `merged: false`, read the message and fix the cause before retrying (once).
6. **Tracking**: update linked issue/task to Done; create residual issues if needed.
7. **Report**: a single message to the user (Italian) with PR merged, SHA, green CI, what remains.

## Verification
- `merged: true` and SHA present in the API response.
- PR closed and merged on GitHub.
- CI green on the target branch after merge.
- Linked issue set to Done.
- No secret in chat/logs.