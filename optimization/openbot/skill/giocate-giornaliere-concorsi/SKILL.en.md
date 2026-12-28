---
name: Daily contest plays
description: Runs the daily free plays of contests using the persistent OpenBot
  browser, with no purchases, handling CAPTCHAs with browser takeover and email
  confirmations, and reports outcomes in chat. Use it when there are calendars or
  draws to play every day.
---

## Procedure

1. Open `openbot_browser` on the persistent session and retrieve credentials with `list_logins`; log in with `submit_secret`. Never write passwords, OTPs or sensitive data in chat.
2. Read the contest rules, if available, to learn the play limit and participation requirements.
3. Open each site in the daily list and check whether a play is available: for calendars open the current day and start the game; for draws check that the play button is active.
4. Make a single play per site. If the button is disabled or the limit is already reached, mark `already played` and do not force it in any way.
5. Skip contests that require follow, like, comment, DM or Story on Instagram or Facebook.
6. Do not pay, purchase, activate new newsletters or change marketing consents.
7. If a CAPTCHA appears, stop on that site and ask the user to solve it with browser takeover on the indicated tab (tab_id or title): do not try to bypass it, because the session stays in the browser and the user sees the same page. As soon as they finish, take a fresh snapshot of that tab, resume from the same point without recompiling from scratch, verify the outcome and record it.
8. After submission, if an email confirmation (double opt-in) is required, warn the user that they must click the link in the email inbox and mark the subscription incomplete until confirmed: without that click the subscription stays incomplete.
9. If a password is wrong or data is missing, stop on that site and report what is needed to proceed.
10. Fill forms only with data provided by the user (contacts from the OpenBot Vault). Do not invent or infer missing data.
11. Before submission check the screenshot/snapshot of the filled form. If the play is authorized by the routine or the user, proceed without asking for another confirmation; stop only for payment, purchase, CAPTCHA, email confirmation, password or missing data that only the user has. Never pay or purchase.
12. Send screenshots of filled forms and outcomes directly in chat when they help clarify an outcome or a block.
13. Update the contest registry (OpenBot table or file in the working folder) if it exists, with link, status, outcome and deadline.
14. Close with a single message in Italian: one line per contest with `won` / `not won` / `already played` / `skipped` / `waiting for email confirmation` / `blocked` and a short reason. If there is nothing to play, write nothing.

## Expected result

- A single final message in Italian, concise, one line per contest with outcome.
- Screenshots of outcomes attached in chat when useful.
- No payment or purchase.
- Contest registry updated, if it exists.
- No sensitive data, passwords or keys in chat.
- CAPTCHAs solved with browser takeover and email confirmations tracked to closure.

## Verification

- Check that every contest has a line with outcome and reason.
- Compare reported outcomes with screenshots and the registry.
- If a site is blocked, the line must state what is needed to unblock it.
- After a CAPTCHA is solved, check that a fresh snapshot was taken and the outcome recorded.
- For each double opt-in, check that the subscription is marked incomplete until the user confirms the click on the email.