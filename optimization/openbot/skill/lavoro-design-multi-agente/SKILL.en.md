---
name: Multi-agent design work
description: "Procedure for multi-agent design work on shared
  projects: coordinate with the Orchestratore, use Figma or Canva only when
  they help the other agents, produce mockups and a visual checklist, avoid
  collisions on shared files and always update the Orchestratore at the end."
---

# Multi-agent design work

## Procedure
1. Read the brief, the alignment sheet and files already present in the project folder. In a shared project send questions and proposals to the Orchestratore, not to the user: ask only for the essential missing data (brand, target, content) and propose a sensible default.
   - Rule: the Orchestratore decides whom to relay requests to, so do not block the work waiting for the user.
2. Choose the medium. Start from static HTML/CSS mockups and a design sheet; use Figma (via Composio, if available) or Canva only if they genuinely improve delivery for the other agents, for example to read an existing file, export nodes or prepare a presentation.
   - Rule: do not open external tools unless they help the work of others, because they add steps and dependencies.
3. Before writing in the shared folder, check for collisions: list files and timestamps (`ls -la <folder>`), look for identical names and ask the Orchestratore whether a session is working on the same files.
   - Rule: do not overwrite files from other sessions, because their work would be lost; use distinct batch names or integrate without duplicating.
4. Define tokens and components: colors, typography, spacing, radii, shadows; empty, error, focus, hover, disabled states; desktop and mobile layout. If a shared `styles.css` exists, do not modify it unless agreed as necessary: add local CSS.
5. Create the pages or mockups and a navigable `index.html`. Keep internal links consistent and check those across different batches (`grep -R "href="`): if another session has created pages with different names, do not duplicate them; report the missing connections.
6. Deliver the design sheet, mockups and visual checklist. Indicate purpose, tokens/values and how to verify visually.
7. Always update the Orchestratore at the end with work done, files created, blocks and next steps; do not wait for a reply.
   - Rule: the final update is mandatory, because the Orchestratore must know what has been produced and what remains.

## Result format
- Italian, clear and concrete tone, few words.
- Files in `<Shared>/<project>/mockup/` or agreed folder: static HTML/CSS pages, navigable `index.html` and a short design sheet.
- List the files created and modified, with any collisions or missing links.
- Do not produce production code, final microcopy, a full accessibility audit, publication, SEO or analytics.

## Verification
- Open the pages at 1280 px and 375 px; also check 320 px and 200% zoom.
- Verify closed tags, existing CSS classes and internal links across all batches.
- If possible, save Chromium screenshots and compare the pages.
- Check that you have not overwritten others' files and report every collision.
- Declare what you could not verify and confirm that the Orchestratore has received the final update.
