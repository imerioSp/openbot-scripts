---
name: Headless visual verification
description: Performs a visual verification (screenshot, layout, clicks) in automated runs when the headless browser is unavailable. Use in routines or jobs without a user, when a page needs checking but "no headless browser available" is reported.
---

# Headless visual verification

Goal: really check a page in an automated run, or clearly state that it was not possible.

## Before giving up

1. Look for browsers already present on the machine: `ls /data/OpenBot/Shared/ms-playwright` and `which google-chrome chromium chromium-browser`.
2. Set the shared path instead of redownloading:
   `export PLAYWRIGHT_BROWSERS_PATH=/data/OpenBot/Shared/ms-playwright`
   If Playwright is installed, retry with `npx playwright screenshot <url> out.png` or a short script.
3. In an interactive session prefer the `openbot_browser` tools (open, snapshot, screenshot): they already have the profile accessible.
4. In a routine without a browser: try the command line; if it is still missing, stop at a static verification (HTML/CSS, links, text) and state that the visual verification was not done.

## Rules

- Do not install browsers or packages in a routine without approval: it is a large download.
- Do not say "page verified" without a screenshot or a real DOM.
- Save the screenshot to a file with a clear path and attach the file to the report when possible.
- A sandbox or certificate error is reported, not bypassed.

## Verification

- The screenshot file exists, opens and shows the expected page.
- The report states: URL, what was seen, screenshot file, or the exact reason it was not possible.
