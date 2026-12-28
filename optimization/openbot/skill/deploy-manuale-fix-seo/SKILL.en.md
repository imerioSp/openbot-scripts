---
name: Manual SEO fix deploy
description: "Coordinates a manual production deploy of an SEO fix when CI is blocked: has FrontendBot prepare and verify the fix, has DevOpsBot publish a noindex preview, checks 301, sitemap and feed, and only with reviewers' OK requests go-live and re-verification with seo-audit. Use when an SEO fix must go online without a working CI pipeline."
---

## Procedure

1. **Frame fix and block.**
- Start from the audit report: identify the anomaly, its P level and affected URLs.
- Confirm CI is blocked and the user explicitly requested a manual deploy; without explicit request do not activate any deploy.
- If the fix is unclear or a branch/patch is missing, stop and ask.

2. **Write the brief for FrontendBot.**
- State diagnosis, expected behavior and acceptance criteria: one canonical page for the duplicate, 301 from losing URL to kept one (with and without trailing slash), exclusion of near-duplicates, tests.
- Ask for branch, commit, applicable patch and verification evidence in reply.
- Do not write code: FrontendBot produces the fix.

3. **Verify FrontendBot delivery.**
- Run `npm run build`, `npx vitest run`, `npx astro check`.
- Check the losing URL does not appear in sitemap and feed and that there is one page per pair.
- If build, tests or checks fail, send the error back to FrontendBot and do not proceed: manual deploy skips automatic CI controls.

4. **Hand off to DevOpsBot.**
- Pass branch/commit/patch and evidence, explicitly requesting: first a noindex preview, production only after explicit OK from Test Engineer and CodeReviewBot, no production changes before.
- Get confirmation it has not deployed yet: code must exist before deploy.

5. **Validate the noindex preview.**
- Verify noindex (header or meta), that the old URL responds 301 and that the target has trailing slash: a 301 to URL without slash produces a second 308.
- Verify one entry in sitemap and feed and that other pages are unchanged.
- Useful commands: `curl -sI <url>`, `curl -s <url>/sitemap.xml`, `curl -s <url>/feed.xml`.
- If 301 or duplicates are wrong, report to FrontendBot/DevOpsBot and do not request go-live.

6. **Collect explicit OKs.**
- Need OK from Test Engineer and CodeReviewBot plus the user; without all do not request production.
- If a reviewer requests changes, return to step 3.

7. **After deploy, re-verify live.**
- Check 200 on main pages and feed, 301 from old URL, one entry in sitemap/feed, security headers present, no noindex.
- Re-run `seo-audit` on live and compare P1/P2/P3 counts with initial audit.
- Use `check-headers --production` if available for headers.

8. **Close the loop.**
- Report outcome, SHA, preview and live URLs, checks performed.
- Note that manual deploy does not close the pull request: branch is in production but main is not, so merge when CI is green again.

## Expected result
- A short summary in Italian for the user: what was fixed, deploy status, live checks with P1/P2/P3 counts, what remains open and next step.
- No deploy or production change without explicit request and reviewers' OK.

## How to verify
- **Preview:** noindex active, old URL 301 to kept page with trailing slash, one entry in sitemap and feed.
- **Live:** pages and feed 200, correct 301, no noindex, headers present, `seo-audit` without regressions and P1 at 0 or justified.
- **Report:** every declared action has evidence (command, URL, count).
