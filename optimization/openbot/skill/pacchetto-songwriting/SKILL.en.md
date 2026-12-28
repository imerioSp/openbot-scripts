---
name: Songwriting package
description: "Defines the output package of a track (metadata, lyrics, social SEO, cover art) and the channel guidelines for ItPhonk, spim ai project and translations. Use when preparing or reviewing a track before production."
---

# Songwriting package

## When to use it
Before generating or reviewing a track: fix the output fields, the channel guideline and the cover art prompt. It does not replace production (Suno/Gemini), it completes it.

## Language rule
- Production notes, arrangement and cover art prompt: in English.
- Lyrics and caption: in the language of the target market.
- If the market is not declared, ask in a single card before writing.

## Output fields (all required)
- `title`: short and viral title.
- `bpm`: integer consistent with the genre.
- `key`: key (e.g. "F Minor").
- `mood`: short description.
- `music_specifications`: details for audio generation (tempo, instruments, drums, bass, synth, vocals, progression, production).
- `lyrics_and_arrangement`: full structure with tags `[Intro] [Chorus] [Verse 1] [Pre-Chorus] [Verse 2] [Bridge] [Outro]`, production cues in English and lyrics in the market language.
- `youtube_titles`: exactly 3 high-CTR titles, 45-65 characters, exact meme/keyword in the first 35, no misleading clickbait.
- `best_youtube_title_index` (0-2) and `youtube_title_rationale`.
- `hook_variants`: 3 hook variants, max 3 words each.
- `youtube_description`: SEO, hook in the first 2 lines, 3-5 targeted hashtags at the end.
- `tiktok_caption`: searchable query (title + meme/genre + use-case) in the first 100 characters, short CTA, 3-5 niche hashtags (no #fyp/#foryou/#viral).
- `instagram_caption`: first line under 90 characters, 2-3 keyword-rich lines, DM-share CTA, 3-5 targeted hashtags.
- `threads_post`: conversational, max 320 characters, direct question, max 1 hashtag.
- `hashtags`: 10 targeted hashtags, without `#`.
- `thumbnail_hook`: 2-3 UPPERCASE high-CTR words.
- `cover_art_prompt`: detailed English image prompt (see below).

## Hooks and virality
- Quick hook within 3-5 seconds: unusual audio element, verbal hook or odd drop.
- Aesthetic/semantic contrast: ironic lyrics over epic production.
- Memeable sections with Break + Drop for UGC.
- First-person POV, recognizable micro-experiences with humorous twist.

## Channel guidelines
### ItPhonk
- Italian cult quote hook within the first 3 seconds; drop 132-145 BPM with distorted 808s and hyper-energetic vocals.
- SEO title only in Italian: "Cult Quote" + "Funk"; no bilingual titles.
- Replicate top formats; avoid already rejected names (example: Enrico Papi).
- If 0-3s retention is weak, bring the drop forward and raise vocal energy.

### spim ai project
- Global exact-name snack/food trends, 128-150 BPM Eurodance; title 100% viral product name.
- Hook and drop within 0-3 seconds: vocal hype or crunch.
- Avoid generic or ambiguous foods without a hook.

### Translations
- Monolingual release: a single target (IT, CS, ES, EN, DE, FR); bilingual titles or multiple versions in the same release are forbidden.
- Localize lyrics and phonetics, not BPM or dance formula; keep the original hook.
- Keep viral choruses and meter in the target language.

## Cover art
The `cover_art_prompt` must describe:
- iconic, hyper-recognizable central subject, readable even at 64x64 px;
- 1:1 editorial camera, shallow depth of field, clean background;
- dramatic rim lighting and sharp light/shadow separation;
- saturated dual-tone palette with a single dominant accent;
- explicit technical constraints: "no text inside the image", "no watermarks", "3000x3000px resolution".

Absolute ban on text, letters, numbers, logos or badges in the image.

## Examples
Use few real examples: 2 winning tracks from the catalog (replicate energy, clarity and format) and 1 anti-example (avoid defects and discarded style). No long lists.

## Verification
- All fields present and non-empty.
- 3 YouTube titles, 3 hooks, 10 hashtags; lengths respected.
- Cover prompt without text and with 3000x3000px.
- Lyrics in the market language, production notes in English.
