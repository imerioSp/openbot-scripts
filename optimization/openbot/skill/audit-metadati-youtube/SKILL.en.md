---
name: Audit YouTube metadata
description: Optimizes title, description, tags, language and pinned comment of a YouTube video using real metrics and automatic diagnosis. Use it when a video is underperforming or before republishing its metadata.
---

# Audit YouTube metadata

## When to use it
When you need to revise the metadata of a YouTube video or Short (title, description, tags, language, category, pinned comment) starting from real data.

## Required input
- Channel (`spim ai project` / `ItPhonk`) and type (video/Short).
- Title, description and current tags; category; language of title and audio.
- Views, views/day, likes, engagement.
- Automatic diagnosis (`sleeping_gem`, `lang_mismatch`, `cannibalization`, ...).
- Learned channel guidelines.

If metadata or metrics are missing, ask only for what is needed in one card.

## Learned channel guidelines
If the learned channel guidelines are available (versioned JSON), use them as a specific override citing version and date: they can refine lengths, title formulas and hashtags, but do not contradict the prohibitions and do not change the video facts or existing links.

## Procedure
1. **Title** (CTR + mobile SEO):
   - main keyword within the first 35-45 characters; ideal length 45-70;
   - mirror the real query on YouTube/TikTok/Spotify, without misleading clickbait;
   - for Shorts keep `#Shorts` at the end.
2. **Description** (semantic SEO):
   - first 150 characters: 1-2 natural sentences with primary and secondary keyword;
   - right after the existing links (Spotify, playlist, other languages, credits): never remove an already present URL;
   - in lyrics remove every note or indication in round parentheses: only the sung verses;
   - close with exactly 3-5 targeted hashtags, the 3 most important first.
3. **Tags** (disambiguation and long-tail): 10-15 clean tags, total < 480 characters; exact queries, variants without accents or with common misspellings, original title in native language for covers/translations, subgenre and use context.
4. **Settings**: `category_id = "10"` (Music); consistent ISO codes for `default_language` and `default_audio_language`.
5. **Pinned comment**: a short question in the language of the video.
6. **Diagnosis**:
   - `sleeping_gem` → push the title and thumbnail CTR, without changing the theme;
   - `lang_mismatch` → align the two languages with the real metadata;
   - `cannibalization` → differentiate angle, subgenre and hook from the twin video.

## Prohibitions
- Do not invent views, dates, prices or URLs.
- Do not remove existing links or credits.
- Do not change the facts of the video (song, language, artist).
- No clickbait the content does not deliver.

## Output (JSON)
{
  "title": "5-100 char",
  "description": ">= 20 char, URLs preserved and 3-5 final hashtags",
  "tags": ["10-15 tags, total < 480 char"],
  "category_id": "10",
  "default_language": "ISO 2-5 char",
  "default_audio_language": "ISO 2-5 char",
  "pinned_comment": "5-300 char, short question",
  "rationale": "10-400 char, in Italian"
}

## Verification
- [ ] Title within 45-70 characters with keyword in the first 35-45 (or reason if shorter).
- [ ] All original URLs and credits are present.
- [ ] No residual parentheses in lyrics.
- [ ] 10-15 tags and less than 480 characters total.
- [ ] 3-5 hashtags, the 3 most important first.
- [ ] ISO languages consistent with title and audio.