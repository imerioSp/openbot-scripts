---
name: Preview smoke test
description: Runs a reusable smoke test on a preview or a freshly
  deployed site (HTTP, redirects, assets, console, mobile on real WebKit for
  iPhone). Use it before a merge or after a deploy when you need a quick,
  repeatable check.
---

# Preview smoke test

## Input
URL of the preview or the site. If none is given, use the one from the most recent deploy.

## Script
1. Reuse the smoke scripts already in the repo; if they are missing, write them in the repo's `scripts/`, not in temporary files, so the checks stay repeatable in CI.
2. Review the scripts before running them:
   - normalize sitemap URLs with and without a trailing slash, because one of the two forms may answer 404;
   - treat an empty or corrupted catalog as a valid outcome, because a crash hides the real state;
   - restore the test data exactly (backup first, restore after), because the preview shares data;
   - don't use fixed temporary paths, because overlapping runs overwrite each other.
3. Try the scripts on the preview and fix only the scripts, not the product.
4. Document the commands in the README and commit the scripts to the repo for CI.

## HTTP checks
1. Status of key pages: home, login, an internal page, sitemap.xml, robots.txt.
2. No unexpected redirects; follow the chain and record every hop.
3. Main assets: CSS, JS, images, and fonts answer 200 and from the same environment.
4. Essential headers: content-type, cache, basic security. Report mixed content.
5. No 5xx and no 404 on URLs present in the sitemap.

## Browser checks
1. Open the preview with `openbot_browser` and take a snapshot.
2. Console: new errors and warnings. Network: failed or blocked requests.
3. Try the main flow read-only: home, navigation, search, form without submitting.
4. Mobile viewport 390x844: menu, text, and CTA stay usable; screenshot.
5. For mobile checks on iPhone use the real WebKit engine with the `pw-webkit` wrapper, not Chromium emulation, because only WebKit reproduces the Safari engine; consider the Chromium result only indicative.
6. If WebKit doesn't start, run `sh /data/tools/playwright/fix-webkit-libs.sh` (idempotent) and verify that an `https` page loads: TLS requires the `libcrypto`/`libssl` symlinks from `pwlibs`. Don't declare a browser "unavailable" without actually verifying it.
7. Don't pay, don't send, don't delete, and don't modify real data.

## Output
A short table: `check | result PASS/FAIL/BLOCKED | evidence`.
Close with: what blocks the merge or the deploy, what is only a warning, and the next step.
If everything passes, one line: `Smoke test PASS on <URL> at <time>`.

## Verification
- Every FAIL has a URL, steps to reproduce it, and a screenshot or log line.
- BLOCKED entries say what is missing (access, environment, data).
- Don't declare PASS without actually opening the page.
- For iPhone checks attach the screenshot produced by `pw-webkit` and state the WebKit engine version used.