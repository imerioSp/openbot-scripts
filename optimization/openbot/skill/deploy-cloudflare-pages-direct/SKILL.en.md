---
name: Deploy Cloudflare Pages (direct upload)
description: Publish a static site to Cloudflare Pages with a direct upload (wrangler), from a terminal or from GitHub Actions after a push. Use when the Pages project is not connected to Git or you need a manual/automatic deploy of a ready static folder, with verification and rollback.
---

# Deploy Cloudflare Pages (direct upload)

## When to use
- The Cloudflare Pages project is not connected to the repository (or the link is broken) and you want to publish the static folder.
- You want an automatic post-push deploy on `main` via GitHub Actions.
- You want a repeatable manual deploy from a terminal.

## Input
- Folder to publish (e.g. `website/`).
- Pages project name and Cloudflare account.
- Cloudflare token with Pages:Edit permission (never in the repo: environment variable or a Vault file).

## Procedure
1. **Pre-flight**: confirm the folder exists and contains the ready site; check branch/commit (`git status`, `git log -1`). Do not include secrets in the published folder.
2. **Secrets**: export `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` (or `CLOUDFLARE_API_TOKEN_FILE`). Never commit tokens or write them into files.
3. **Manual deploy** (from repo root):
   - `CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... PAGES_DIRECTORY=website CLOUDFLARE_PAGES_PROJECT=<name> ./scripts/deploy-cloudflare-pages.sh`
   - Dry run (no publish): `DRY_RUN=true ... ./scripts/deploy-cloudflare-pages.sh`.
4. **Automatic post-push deploy** (GitHub Actions): workflow `.github/workflows/deploy-cloudflare-pages.yml` on push to `main`.
   - Set repo secrets `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` (Settings > Secrets and variables > Actions).
   - The workflow runs the script and publishes `website/`.
5. **Verify**: open the Pages URL (`https://<project>.pages.dev/`) and check status 200, key content, browser console, and assets.
6. **Rollback**: Cloudflare Dashboard > Workers & Pages > project > Deployments > previous deployment > Rollback to this deployment. Then re-check the URL.

## Output
- One line: `project | environment | commit | URL | outcome | rollback`.
- If not deployed: exact blocker (missing secret, permission, wrangler error) and next step.

## Rules
- No secrets in the repo, logs, or shared arguments.
- No spending: use existing plan/resources.
- Do not commit/push unless explicitly requested.
