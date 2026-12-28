---
name: Cookie consent banner
description: Adds or reviews a reusable, compliant cookie consent banner with easy rejection, granular categories and script blocking before consent. Use it when a web project must manage cookies and tracking.
---

# Cookie consent banner

## Goal
A simple-to-use cookie consent, the same across all projects, that does not load trackers before the choice.

## Minimum requirements
- Accept and reject at the same visual level. No banner that hides rejection.
- Separate categories: necessary, analytics, marketing, preferences. Necessary stay always active and explained.
- No non-essential cookie before consent. Block the scripts, not just the banner.
- Link to privacy policy and cookie policy, and a way to reopen preferences.
- Consent saved with date and version, renewed after about 6 months or when the text changes.
- Google Consent Mode v2, if there are Google products: `ad_storage`, `ad_user_data`, `ad_personalization`, `analytics_storage` set to `denied` by default, then updated.
- Short text, in clear Italian, with the data controller's name and why cookies are used.

## Procedure
1. Inventory: list scripts, cookies and third-party domains already present in the project.
2. Reusable internal component (no external CMP unless requested): consent state, categories, buttons, preferences panel, function to reopen them.
3. Load each script only if its category is consented. A single helper `loadIfConsented(category, loader)` avoids scattered checks.
4. Save consent in `localStorage` with a stable key, e.g. `cookie-consent-v1`.
5. Apply and verify on mobile, keyboard, screen reader and with slow JavaScript.

## Verification
- Before consent: no analytics or marketing cookie and no requests to related domains.
- Rejection: analytics and marketing stay off even after a reload.
- Accept analytics only: marketing stays off.
- Preferences reopened and modified: loading changes without reset.
- The banner is reachable and usable with keyboard and at 390 px width.