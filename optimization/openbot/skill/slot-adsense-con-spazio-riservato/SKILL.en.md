---
name: "AdSense slots with reserved space"
description: Integrate manual AdSense units into a static/Astro site with consent, CLS-preventing reserved space and non-intrusive positions. Use it when adding or moving ad slots, when an ad causes layout shift or when you need to verify ads.txt, CTA and consent.
example-prompt: Add AdSense slots to offer cards and lists, without ads near the CTA and without page jumps.
---

# AdSense slots with reserved space

Goal: insert manual ads that do not move the layout, do not start before consent and do not disturb the main call to action.

## Before writing code

1. Collect the `data-ad-slot` IDs of the units (they are public, not secrets) and the decided positions. If missing, ask the user once only.
2. Choose non-intrusive positions: never above the fold, never adjacent to or above the primary CTA, never inside a legal block or a form.
3. Check that `ads.txt` exists with the publisher line and that the CSP allows AdSense origins.

## Implementation

- Create a reusable component that renders only:
  `<ins class="adsbygoogle" data-ad-client=... data-ad-slot=... data-ad-format="auto" data-full-width-responsive="true">`.
  Do not repeat the AdSense script in each component: load it once from the layout.
- Load the script only after consent and fill the slots with
  `(adsbygoogle = window.adsbygoogle || []).push({})` once per `<ins>`
  (check `data-adsbygoogle-status` before pushing).
- Hide the slots until there is consent (e.g. a class on `<html>`), so empty boxes are not left for those who refused. If consent is revoked, remove the tag and hide the slots again.
- Reserve the space with CSS (realistic `min-height` for the format, e.g. 280px desktop and 250px mobile) to avoid layout shift (CLS).
- In lists insert the ad after N cards (e.g. sixth); if the list is shorter, after the last card, so it never ends up out. On very short pages evaluate the space at the bottom.

## Verification

- `lint`, tests and `build` green.
- Search for slot IDs in the generated output to confirm they appear only where expected.
- Check that no ad is near the CTA and that the reserved box does not create visible jumps.
- Report files touched and outcome; no deploy without explicit OK.

## Limits

- Do not manage advertising consent which is the user's CMP's responsibility.
- With Auto ads still active, ads can appear outside the slots: report limiting it from the AdSense panel.
