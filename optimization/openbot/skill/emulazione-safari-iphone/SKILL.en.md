---
name: "Safari iPhone emulation"
description: "Install and use Playwright with WebKit to emulate Safari on iPhone on Linux, choosing an iPhone device descriptor instead of just user agent and viewport. For UI, frontend, pixel and accessibility testing when no real Apple device is available."
---

## Procedure

1. **Define what to verify.**
   - If WebKit engine with iPhone viewport, touch and user agent is enough, proceed with Playwright WebKit.
   - If exact Safari iOS is needed, stop and propose a real iPhone or cloud device service; on Linux there is no real Safari.

2. **Install Playwright and WebKit.**
   - Run `npx playwright install webkit`.
   - Verify with `npx playwright --version`.
   - Rule: if system libraries missing, run `npx playwright install-deps webkit` only after authorization, because it modifies the system.

3. **Use iPhone 15 descriptor with WebKit.**
   - Do not set only user agent and viewport.
   - Node:
```js
const { webkit, devices } = require('playwright');
const iphone = devices['iPhone 15'];
const browser = await webkit.launch();
const context = await browser.newContext({ ...iphone });
const page = await context.newPage();
```
   - Python:
```py
from playwright.sync_api import sync_playwright, devices

with sync_playwright() as p:
    browser = p.webkit.launch()
    context = browser.new_context(**devices["iPhone 15"])
```
   - Rule: always use `webkit` with descriptor, because Chromium with iPhone look does not reproduce Safari engine.

4. **Explore or record flow.**
   - For guided session: `npx playwright codegen --device='iPhone 15' --browser=webkit <URL>`.
   - For existing test, set Playwright project to `webkit` and iPhone 15 descriptor.

5. **Verify emulation is real.**
   - Check engine: `browser.browserType().name()` must return `webkit`.
   - Check viewport, `navigator.maxTouchPoints` and user agent.
   - Run test with `npx playwright test`.
   - Attach a mobile screenshot.
   - Rule: do not trust user agent alone, because it can be faked and doesn't prove engine used.

6. **Document.**
   - Update `/data/tools/playwright/README.md` with install, snippets, descriptor, verification commands, limits and alternatives for real Safari.
   - Rule: explicitly state it is emulated WebKit, because other agents might mistake it for Safari iOS.

7. **Notify interested agents.**
   - Send a short message to those handling tests, frontend, pixel or accessibility (e.g. Test Engineer, FrontendBot, PixelBot, A11y & UX Writer).
   - Include install command, minimal snippet, README path and real Safari limit.

# How the result should be
- A reproducible test running on WebKit with iPhone 15 descriptor.
- Verifiable evidence: engine `webkit`, coherent viewport and touch, screenshot, test outcome.
- Updated README and communication sent.
- Clear distinction between WebKit emulation and real Safari iOS.

# Final verification
- `npx playwright test` passes or error documented.
- An assert fails if engine is not `webkit`.
- Screenshot has iPhone proportions and layout, not desktop.
- README contains copyable commands and limits.
- Recipient agents received instructions and README path.
