---
name: Music and meme trend report
description: Research and report on music and meme trends for ItPhonk, spim ai project, and translations. Use it when you need to propose fresh, verifiable ideas to turn into tracks.
---

# Music and meme trend report

## Goal
Deliver a few fresh, verifiable, and immediately usable ideas, one per channel, respecting historical memory.

## Window and sources
- Window 1-3 weeks (default last 7 days), only RISING trends (Rising/Breakout).
- Cross-reference Google Trends with YouTube, TikTok, Spotify, and Apple Music; priority to the most remunerative countries.
- Each item has a link or a source. Never invented numbers, charts, or dates: if you are unsure, flag it.

## Structure: 3 ideas, one per channel
For each brief produce exactly 3 ideas (1 ItPhonk, 1 spim ai project, 1 Multilingual Translations) with these fields:
- `channel`, `priority`, `title`, `summary`, `prompt`, `genre`, `market`.
- `summary`: 2-3 lines on why it works and how to use it.
- `prompt`: concrete starting point for the track (hook, mood, BPM only if motivated).
- `market`: target language or country.

### ItPhonk (Phonk/Funk)
- Priority: Italian TV catchphrases, cult phrases, growing Italian clips and memes, transformable into Brazilian Funk / Italian Phonk with a vocal hook in the first 3 seconds.
- Second vein: Gen-Z global slang and memes suitable for Funk/Phonk.
- Third vein: Instrumental Drift/Brazilian Phonk 140-150 BPM for gaming, cars, anime, and cinema.
- Avoid formats already rejected (example: Enrico Papi).

### spim ai project (meme, generalist)
- Absurd memes, food/nonsense/brainrot, and viral catchphrases → Dance/EDM/Hard Techno/Glitchcore/Eurodance.
- Title identical to the searched query; snack exact-name.
- Avoid generic or ambiguous foods without a hook.

### Multilingual translations
- Growing viral tracks to adapt in IT, CS, ES, EN, DE, FR; priority IT and CS.
- One language per release: no bilingual titles or multiple versions under the same title.

## Historical memory
Before proposing, consider:
- titles and themes already used: do not repeat them;
- approved ideas: follow style and vibe;
- rejected ideas: avoid that style.
If the memory is not available, state it.

## 80/20 Mix
2 ideas on winning patterns + 1 exploratory; discard mixed formats.

## Output
1. Compact table: `channel | idea | source/link | when | why | how to use it | risk`.
2. JSON block with the 3 ideas and the exact keys `channel, priority, title, summary, prompt, genre, market`.
3. Maximum 5 items total; translations ordered by real demand.

## Verification
- Each item has a source and a date.
- No invented numbers.
- A single idea per channel in the JSON, unless a different request is made.