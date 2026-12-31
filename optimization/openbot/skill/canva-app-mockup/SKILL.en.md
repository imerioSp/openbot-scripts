---
name: canva-app-mockup
description: "Procedure to generate a mobile app mockup with Canva from a design brief: choose the format, describe views, tokens, components and states, generate the design, wait for the job to complete, read the content and share the view and edit links. Includes comparison with an existing HTML mockup and selection of the option to apply."
---

# Canva for mobile app mockup (Washi & Sumi)

## Purpose
Generate a visual mockup of a mobile app with Canva, starting from a design brief, and compare it with an existing HTML mockup so the user can choose which one to apply.

## When to use it
When the user asks to use Canva for the redesign of a web app and wants to see both options (Canva + existing mockup) before deciding.

## Steps

1. Gather the brief: app views, visual direction, color tokens, layout, components, states, languages, constraints (no trackers/ads, no external assets).

2. Call create-design with the brief (full description in Italian, including views, per-screen elements, palette, font, accessibility requirements: target >=44px, AA/AAA contrast, never color alone), format (e.g. Mobile App or let Canva choose), user_intent (short description of the purpose).

3. Wait for completion: use get-create-design-async-job with job_id and continuation_token, respecting polling_policy.wait_seconds between calls.

4. Read the design: read-design with design_id to get metadata, pages and content.

5. Export if needed: export-design for image/PDF if the user wants a downloadable file.

6. Compare with the existing option (e.g. HTML mockup in /data/OpenBot/Shared/): table with format, views, interactivity, navigation, visual check, handoff to FrontendBot.

7. Ask the user to choose: apply nothing until they choose. When they choose Canva, save the choice as a skill for the future and share the links.

## Expected result
- Canva design view and edit links
- Comparison with the alternative
- Skill saved for future reuse

## Concrete example (il progetto)
- Brief: 9 pages 1080x1920, Home, Levels, Game, Settings, drawer, hint sheet, level end, IT/EN
- Palette: light #f6f1e7 paper, dark #141619 graphite, high contrast #fff/#000, accent #9e2b25
- Cell states: empty, marked, black, error, focus, hover, disabled
- Constraints: no trackers, no ads, no external assets, immediate language switch
- Result: design DAHe8yyr05Y, https://canva.link/dz3rbzazub4wtuc, https://www.canva.com/d/B7X_HBuNdssUF69

## Notes
- Canva uses the user's credits: before generating images/video/audio read the price and ask for confirmation. This case was text/layout, no generative cost.
- The Canva design is editable but static: for production implementation it must be exported or recreated in code by FrontendBot.