---
name: Notion reordering
description: "Workflow to reorder and organize pages and databases in Notion: inventory, diagnostics, pre-reorder backup, creation of hubs and subpages, rename via update_properties, index updates. Use when the user wants to clean up/reorder a Notion workspace or when structural waste emerges (duplicate pages, overly long pages, orphan pages)."
---

# Notion reordering

## Goal
Make a Notion workspace readable without losing or duplicating content, staying within the permissions granted by the user. Reordering must always be reversible or at least protectable with a backup.

## Workflow

1. **Inventory**
   - Search pages and databases: `notion-search` with generic queries (`project`, `app`, `bot`, `analysis`, etc.).
   - Fetch each page once and save title, sections and length (word count).
   - Do not open the same page more than once.
   - Classify: databases, top-level pages, subpages.

2. **Diagnosis**
   - Duplicates or overlapping content (e.g. main page with superseded analysis + separate history).
   - Similar groups to merge under a hub.
   - Overly long pages: threshold ~8-10 sections or ~1500 words.
   - Orphan pages with no links.

3. **Pre-reorder backup**
   - Before each "spoke" (splitting or reorganization), create a subpage `Backup pre-reorder` with the full original content.
   - Clean the copied content: the fetch `text` includes a `<page ...>...</page>` wrapper; remove wrapper, `<properties>`, `<iconMetadata>`, `<ancestor-path>` before saving.

4. **Create hubs and subpages**
   - Hub: fixed sections Objective, Status, Decisions, Index, Links.
   - Index: links to subpages (native Notion mentions, not raw markdown).
   - Subpages: content of corresponding sections + "Linked documents" section pointing to the hub.
   - Delete nothing: the original page stays as "original" or as backup.

5. **Rename**
   - Use `notion-update-page` with `command: "update_properties"` and `properties: { title: "New title" }`.
   - Do not use `replace_content` with `allow_deleting_content: true` (deletes content).
   - Renaming is reversible (restore the old title).

6. **Update indices**
   - Native Notion mentions resolve the updated title automatically: verify before `update_content`.
   - If the visible link text is old, use `update_content` with minimal `old_str`/`new_str` matching once.
   - Never `replace_content` without confirmation.

## Common constraints
- Never delete, merge or archive without explicit user ok.
- Do not touch databases without need and without ok.
- No spending, no sending, no changes to Linear/GitHub without permission.
- If an operation requires `allow_deleting_content: true`, skip it and report it.
- Limit: do not go beyond the user's perimeter.

## Verification
- Re-fetch modified pages and confirm title, content and links.
- Compare backup and original/after content.
- Report: created/modified pages (title + URL), skipped with reason, points needing ok.
