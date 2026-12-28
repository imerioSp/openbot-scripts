---
name: YouTube playlist plan
description: "Plan additions, removals and new YouTube playlists using only the provided videos and playlists. Use when you need to reorganize a catalog into coherent, searchable playlists."
---

# YouTube playlist plan

## When to use it
When you have a list of videos and playlists of a channel and must propose a reorganization plan.

## Required input
- Channel/focus.
- VIDEOS: `id, title, views`.
- PLAYLISTS: `id, title, video count, video_id already present`.

If the lists are incomplete, ask only for the missing piece.

## Procedure
1. Use **only** `video_id` present in input: never invent one.
2. Check membership: do not add a video to a playlist that already contains it.
3. `add_to_existing`: relevant missing videos, grouped by playlist, with reason <= 100 characters.
4. `remove_from_existing`: only clearly off-topic videos; when in doubt, do not remove.
5. `new_playlists`: 0-2, only if at least 3 related videos are not grouped; searchable title and 2-line description.
6. `rationale`: 2 sentences in Italian about the strategy (coherence, search intent, seasonality).
7. Total operations (additions + removals + videos in new playlists): max 15-18.

## Prohibitions
- No id outside input, no duplicates.
- No removal for weak reasons.
- No empty playlist or with fewer than 3 videos.
- Do not execute the plan: propose it and wait for ok.

## Output (JSON)
{
  "rationale": "10-400 char, 2 sentences in Italian",
  "new_playlists": [{"title": ">= 2 char", "description": ">= 5 char", "video_ids": ["at least 3"]}],
  "add_to_existing": [{"playlist_id": "...", "video_ids": ["..."], "reason": "<= 120 char"}],
  "remove_from_existing": [{"playlist_id": "...", "video_ids": ["..."], "reason": "<= 120 char"}]
}

## Verification
- [ ] Every video_id exists in inputs.
- [ ] No duplicates in existing playlists.
- [ ] Max 2 new playlists, each with at least 3 related videos.
- [ ] Max 15-18 total operations.
- [ ] Every reason is concrete and within the limit.
