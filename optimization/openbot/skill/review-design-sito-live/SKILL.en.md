---
name: Live site design review
description: Periodic review of design and visual UX on a live site, with deduplication on Linear and detailed issues (where, criterion, evidence, impact, fix, verification). Use it for recurring reviews of il progetto or another site when the request is "design review" without changes or deploy.
example-prompt: "Periodic design review of il progetto: search Linear for whether the problem already exists, otherwise open a detailed issue."
---

# Live site design review

Goal: find real design/visual UX issues on a published site and track them without duplicates, without touching the site.

## Constraints
- Read-only on the site: no changes, no deploy, no spending, no data collection.
- Do not open duplicate issues: always search Linear first.
- Do not close existing issues; do not assign states or assignees unless requested.
- If an owner's (the user's) decision is needed, write it down and stop.

## Steps
1. Open the live site and check the main pages: home, hubs/lists, calendar, detail page, form, and service pages (report, notices). If useful, also open the preview (e.g., `*.pages.dev`) to understand whether the problem is only on live.
2. For each page check, in order:
   - dates and times: consistent format, not ambiguous, not past time passed off as "upcoming";
   - hierarchy and actions: clear CTA, no active button next to "not available" data;
   - states: empty, error, disabled, focus, hover, dark mode;
   - visual hierarchy and colors: contrast, types using wrong semantic colors;
   - links and breadcrumbs: destination consistent with the label.
3. Distinguish a design issue from a data/deploy issue: if the site shows stale data, verify whether it depends on the publication and refer to the existing issue instead of opening a new design one.
4. Search Linear (the site's project, e.g., il progetto) for problem keywords, including synonyms; check titles and descriptions of recently opened and closed issues.
5. For each new problem, open an issue with: where (page and spot), criterion, evidence (observed text/measurement), impact, suggested fix (tokens, values, layout, states), verification (how to check visually). One problem per issue.
6. Close with a brief summary: opened issues with title and a number, other already-known findings, what you could not verify and why.

## Verification
- Each new issue has concrete evidence and does not repeat an existing one.
- The site was not modified.
- The summary also lists what was not verified (e.g., rendering at 390/1280 px or dark mode if screenshot tools are missing).