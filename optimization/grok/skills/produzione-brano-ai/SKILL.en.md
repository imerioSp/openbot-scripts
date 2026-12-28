---
name: "Produzione brano AI"
description: "Use it for every new AI song to produce: translation of a track with a cover tool, or an instrumental generated track, using shared scripts (including transcribe_audio.en.py) up to master, long video, Short, SEO package and delivery to a cloud archive. Never publish anything."
---
# AI Song Production (from request to delivery)

## Fixed rules
- Never publish anything, on any platform. Publication is handled by the social agent, who always asks the user for approval.
- Translations of other people's tracks: no Content ID and no digital distributor without publisher permission. Publication only where allowed, with complete credits of the original and the note "unofficial adaptation generated with AI".
- Tracks inspired by games, films or brands: no original audio or samples, no logo or brand in graphics, original title. Brand name goes only in tags and description, with the note "fan-made tribute, not affiliated".
- Never print API keys.
- Choose the engine with the project's default settings. Ask the user only if the request does not say which one to use and it is not clear from the defaults.
- If the idea arrives already decided (language, engine, voice or instrumental), do not re-ask questions.
- For repetitive activities (mastering, transcription, lyric video, audio measurements) first use shared scripts and follow the shared Python scripts skill instead of rewriting scripts from scratch for every track.

## 1. Text and style
- Translation: look for structure, BPM, key, authors, publishers and official link of the original. Write a singable text that respects syllables and structure, with section tags and hook keywords left in original language if they sound better. Do not copy the full original text.
- Write a short style prompt, plus one line of elements to exclude.
- Save text in UTF-8 both as .txt and as .html page with meta charset utf-8 and a textarea, from which the browser copies text without ruining accents. Do not use a local server that does not declare UTF-8.
- Instrumental: just the style prompt (BPM, instruments, mood), without text.

## 2. Generation
- Cover: if needed, the user uploads the original first to their own generation tool account. Paste text, style, exclusions and title. Before generating, verify accents are correct. Create only once, do not download anything and return links and durations of variants.
- Let the user choose the variant. Then download only that one, in WAV and not MP3, if plan downloads are limited: check how many remain.
- Instrumental generation via API: use the pipeline configured by the user. Verify the instrumental with `musica/transcribe_audio.en.py` to exclude voices.
- Close any local servers started for the browser.

## 3. Mastering, video, SEO and delivery
- Mastering: use `musica/master_audio.en.py` to bring audio to -12 LUFS with brickwall limiter, true peak at -1 dBTP and WAV PCM 24 bit (`--input`, `--output`, `--target-lufs`, `--ceiling`, `--report`, `--measure-only`). Before passing audio to AAC 320k, lower limiter ceiling to about -2 dBTP, so final MP4 stays below -1 dBTP.
- Transcription: use `musica/transcribe_audio.en.py` (`--input`, `--output`, `--srt`, `--txt`, `--language`, `--lyrics-file`) to get per-word timestamps, SRT file and text synchronized to what is actually sung. When `GROQ_API_KEY` is configured, prefer `--backend groq`, keeping local backend as fallback.
- 1920x1080 video and 9:16 Short: use `musica/render_lyric_video.en.py` (`--audio`, `--lyrics`, `--image`, `--output`, `--format 16:9` for long video and `--format 9:16 --start ... --end ...` for Short of 15-25 seconds on the hook, plus `--title`). For instrumental, animated cover. No real person faces or logos. Also prepare thumbnail.
- SEO package in video language: 3 titles, description with credits and rights note, about 15 tags, hashtags, Short title and playlist.
- Measure final MP4s (LUFS, true peak, duration and resolution).
- Upload everything to a dedicated track subfolder in the project cloud archive.
- Report links, measures, proposed title and uncertain verses.

## 4. Delivery
- Single final message to user with links, measures and verses to re-listen.
- Pass local paths and links to the social agent for preview, reminding them that explicit user approval is needed before publishing.

## Savings
- Do not re-plan: follow these steps.
- Reuse shared scripts; if you must add an option or a new reusable script, version it there following the shared Python scripts skill.
- Delegate only long steps (text, generation, video) and group work into few agents.
- Do not download files just to compare them in chat: send links.
