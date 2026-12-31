---
id: local-skill-import-md-notion-subpages
name: Import .md as Notion subpages
description: Scans Notion pages for links to local .md files, imports them as
  Notion subpages under the correct project hub and replaces the links with
  native Notion mentions.
---

## Purpose
Scan project hub Notion pages for links to local `.md` files (`/data/OpenBot/Shared/*.md`), import them as Notion subpages under the correct project hub and replace the links with native Notion mentions (`<mention>`).

## When to use
When there are `.md` files in `/data/OpenBot/Shared/` linked from Notion pages and they need to become native on Notion.

## Steps (generic, reusable)
1. Scan each project hub Notion page for links to `/data/OpenBot/Shared/*.md`.
2. For each link found, read the corresponding `.md` file from the shell.
3. Determine the correct project hub from the referencing page.
4. Create a Notion subpage with the `.md` file content under that hub using `notion-create-pages`.
5. Replace the `.md` link in the Notion page with a native mention using `notion-update-page` with `content_updates` (`old_str` → `new_str`, `replace_all_matches: true`).
6. Verify that no local `.md` link remains, except those excluded by plan.

## Exclusions
Files excluded by plan (e.g. `progetto-pre-analisi-2026-12-26.md`) must not be imported and their links remain.