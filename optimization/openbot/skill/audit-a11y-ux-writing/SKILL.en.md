---
name: audit-a11y-ux-writing
description: Checklist for accessibility (WCAG 2.2 AA) and UX writing audits in Italian on web pages/UI. Use it when you need to review a screen, a flow, or interface copy.
---

# Accessibility and UX writing audit

## Objective
Produce a short, actionable report: issues found, user impact, concrete fix.

## Procedure
1. **Context**: identify page/flow, user goal, main device (mobile/desktop).
2. **Automatic check** (if you have a URL or a local build): start from tool output, never from the verdict:
   - `pa11y --standard WCAG2AA --reporter json <url>`
   - `axe <url> --tags wcag2a,wcag2aa,wcag21aa,wcag22aa`
   - Lighthouse (CLI or MCP): `lighthouse <url> --chrome-flags="--headless=new --no-sandbox" --output=json --output-path=/tmp/opencode/lh.json` or the MCP tool `lighthouse`. Useful for accessibility, best practices and SEO together; read the individual audits, not just the score.
   - `achander pair "#999" "#fff"` for a quick contrast check between two colors; `achander audit --file page.html` or `--url https://...` for a quick WCAG 2.2 audit (complements axe-core and Lighthouse, useful for a before/after check after a fix).
   - For a whole-site check: `siteone-crawler` (if available) gives an overview; then verify the flagged points manually.
   - If the browser is not found, point to the shared Chrome: `CHROME_PATH=/data/OpenBot/Shared/ms-playwright/<chrome executable>`.
   Open every report, verify it is real, and assign priority; do not report raw noise.
3. **Mobile check** (touch targets, focus, layout): use WebKit with iPhone emulation. Run `pw-webkit my-script.js`; in the code `webkit.launch({ headless: false })` and `newContext({ ...devices['iPhone 15'] })`, letting the wrapper handle the display with Xvfb (`headless: true` does not work without an EGL display). Treat it as WebKit, not iOS Safari: reliable for rendering and JS, not for Apple-exclusive features (pay, passkey), so do not attribute Safari iOS-specific behaviors to it.
4. **Accessibility (WCAG 2.2 AA)**: check keyboard (tab order, visible focus, no traps), screen reader (names/roles/states, landmark, heading), contrast and text (size, spacing), forms (labels, errors, hints), media/icons (alt/text), states (empty, loading, error, success), skip-links and touch targets.
5. **UX writing (Italian)**: clear and consistent microcopy, same term for same thing, action verbs, errors that explain what happened and how to fix it, no useless jargon, consistent tone.
6. **Priority**: order by impact (blocking / high / medium / low).

## Output
- Issue list: `where | issue | impact | suggested fix | priority`.
- Max 10 points, the most severe first. If data is missing, say so.

## Verification
- Every issue points to a concrete element.
- Every fix is applicable without ambiguity.
- The mobile checks state they were done in WebKit with iPhone emulation, not on iOS Safari.