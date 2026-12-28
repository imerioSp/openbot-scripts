---
name: CAPTCHA handling with guided takeover
description: "Handles a CAPTCHA without bypassing it: recognizes the block, asks for
  human takeover in the persistent browser, waits for the outcome and resumes the
  flow. Use it when a form, login or contest page shows a CAPTCHA you cannot
  complete yourself."
---

# CAPTCHA handling with guided takeover

## Outcome

The CAPTCHA is solved by a person, or the block is reported clearly. You never try to solve or bypass it yourself.

## Procedure

1. Recognize the block: text "captcha", "security verification", "I am not a robot", an image to select, or a widget that does not respond.
2. Stop and do not reload the page repeatedly. Blind retries consume the session and do not solve it.
3. In the persistent browser, call `openbot_browser.request_takeover` with reason `captcha`, opening the takeover on the blocked page.
4. Wait for the takeover outcome. When it returns, take a fresh snapshot of the page and verify the CAPTCHA is gone.
5. Resume from the next step of the original flow, without restarting from scratch.
6. If takeover is unavailable or fails twice, report: site, page, CAPTCHA type, what you tried and what is needed.

## In a routine

Do not call `request_takeover` in a routine run. Report the block with site and page and stop there.

## Constraints

- Never solve the CAPTCHA with automatic recognition, external services or fake overlays.
- Never declare a form submitted if the CAPTCHA was not truly passed.
- Do not ask for credentials in chat.

## Verification

The flow resumes from the unlocked page and the next action succeeds, or the block is reported with verifiable data.