---
name: Mobile QA browser
description: "Test a web app in the browser on mobile viewports (iPhone 14 and Pixel 7) and on foldables (Android and iPhone), with a results matrix and evidence. Use it for mobile QA on preview/staging, to check layout, menus, forms, links, console and basic accessibility."
---

# Mobile QA browser

## When to use it
- Before a go-live or after a deploy, to verify a web app on mobile.
- In a weekly QA round across several projects (results matrix per project).
- When you need to know whether a page breaks on a small viewport, whether a menu or form works on touch, and whether contrast or touch targets meet the standard.

Test or staging environments only. Never production. If a test can create real data, stop and report it.

## Profiles (CSS px, approximate when not verified)
Classic:
- iPhone 14: 390x844, deviceScaleFactor 3
- Pixel 7: 412x915, deviceScaleFactor 2.625

Foldable (always, in addition to classic):
- Galaxy Z Fold6 closed 323x792; open 619x720
- Galaxy Z Flip6 393x960
- Pixel 10 Pro Fold open 692x717
- iPhone Duo closed ~466x678; open ~626x890 (derived from native resolution/3, not verified)

In the report always state which foldables you tested and whether they are exact or approximate. If a profile is unknown, declare it.

## Tools
- `openbot_browser.open` to open the page; one tab per device.
- `set_environment` with width, height and deviceScaleFactor: changes only viewport, color scheme and reduced motion, not user agent or engine.
- `snapshot` + `click`/`type`/`press`/`scroll` for actions; `run_script` for known sequences; `evaluate` for targeted checks (overflow, covered or truncated elements, targets <44 px, JS errors). Prefer evaluate/run_script over many snapshots: one snapshot per step.
- `achander` (/data/.local/bin/achander) for contrast and quick WCAG 2.2 audit: `achander pair "#999" "#fff"` for a contrast check, `achander audit --file page.html` or `--url https://...` for a page. Complements axe-core and Lighthouse.
- `screenshot` with `save: true` for evidence.

## Checks
1. Layout: horizontal overflow, covered or truncated elements, usable text and CTAs.
2. Menu: open/close, anchors, touch operation.
3. Form: labels, fields, errors, submit with no real data.
4. Links: reachability and destinations (no dead links or unexpected redirects).
5. Console: new errors and warnings.
6. Basic accessibility: `lang`, H1, images with alt, contrast (`achander`), touch targets >=44 px, tab order.

## Output
Matrix: `profile | result (pass/fail/to verify) | issue | evidence`. Distinguish verified vs suspected. Save immediately to `/data/OpenBot/Shared/giro-test-settimanale/<project>-mobile-qa.md`.

## Limits to declare
- It is Chromium: not Safari/WebKit nor a real device. `set_environment` does not change user agent or engine. For real Safari use WebKit (see skill `emulazione-safari-iphone`), and even there it is not real iOS Safari.
- Touch, gestures, permissions and native iOS behaviors are not covered.
- Paid device farms or Android emulator: propose them to the user only, do not use without ok.

## Timing and round rules
- Max 10 minutes per project; then close the tabs and move on.
- Page not responding within 30 s: close the tab, mark "unreachable" and continue.
- A blocked project does not stop the round.
- Skip projects whose matrix for today is already complete (resume after interruption).
- Do not ask for confirmations and do not wait for input.
- If a test creates real data: stop and report it.
