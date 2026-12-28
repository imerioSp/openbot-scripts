---
name: design-mockup-delivery
description: Procedure for producing design sheets and static HTML/CSS mockups for web apps (tokens, layout, components and states, visual checklist and by-eye verification). Use it when a mockup or a design sheet for a web app must be delivered.
---

# Design and mockup delivery

Goal: deliver design sheets and static mockups (HTML/CSS) with tokens, layout, components and states, plus a visual checklist. No production code, no deploy, no final text.

## Constraints
- Only static, reviewable material: no application logic.
- Final microcopy, legal texts, and a full accessibility audit belong to other roles: use flagged placeholders and name who handles them.
- Do not publish, do not deploy, do not spend, do not collect data.

## Steps
1. Clarify only what is needed: purpose, audience, available content, and brand. If missing, propose a sensible default and flag it.
2. Fill the token sheet: primary/semantic colors and contrast, typography and scales, base spacing (4px), radii, shadows, focus ring, states (empty, error, focus, hover, disabled, loading). Inherit the project's existing tokens instead of inventing them.
3. Define layout and hierarchy: breakpoints (e.g. 320, 768, 1280 px), reusable components, states for every component.
4. Produce the mockup as static HTML in a per-project folder under /data/OpenBot/Shared. Include the main states, not just the happy path.
5. Write a visual checklist: what to look at, where, criterion, how to verify by eye (desktop, mobile, 200% zoom, dark mode if planned).
6. Close with: purpose of the proposal, tokens/values used, how to verify by eye, what was not verified (e.g. real devices, computed styles), and who must take the next step.

## Verification
- The mockup opens without errors and all the planned states are there.
- The checklist is in English and indicates how to check by eye.
- No production files, no deploy, no spending.