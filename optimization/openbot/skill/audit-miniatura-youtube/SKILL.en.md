---
name: Audit YouTube thumbnail
description: Evaluates a 16:9 YouTube thumbnail (legibility, contrast, subject, text) and, if needed, proposes a better concept with overlay text and badge. Use it when you need to decide whether to redo a video cover.
---

# Audit YouTube thumbnail

## When to use it
When you have an existing 16:9 thumbnail and need to understand whether it is already strong or needs to be redone to increase CTR.

## Required input
- Thumbnail image (actually look at it).
- Title, channel and views of the video.

If the image is missing or not legible, say so and ask for it: do not judge from the title.

## Procedure
1. Look at the thumbnail at phone size (about 168x94 px): is the subject recognizable? is the text readable?
2. Evaluate: subject/background contrast, focus, empty space, cut or generic text, presence of logos or real faces, consistency with the title.
3. `already_optimized = true` (i.e. `suggest_new_thumbnail = false`) ONLY if it is visually strong, legible and well crafted. If it looks like a draft, is dull, confusing or improvable for CTR, answer `false`.
4. If `false`, design the concept:
   - iconic central subject, legible at small size;
   - overlay text max 2-3 words in uppercase, high impact;
   - a short badge (e.g. "NEW", the BPM, the language) only if it adds information;
   - image prompt in English, detailed, with "no text inside the image" (text is separate overlay), "no watermarks", 16:9 format.
5. Composition (principles learned from real results):
   - focal subject in the right third with clean rim light; safe zone free in the bottom right for timestamp/native overlays;
   - clean high-contrast left third, because it will host the promotional text;
   - synthetic overlay (2-4 keywords) with solid fonts, legible at phone size;
   - color grading consistent with the genre: neon/dark for Phonk, saturated and vivid tones for dance/pop;
   - graphic elements relevant to lore/franchise and musical mood, never generic decorations.
6. Do not invent data: title, channel and views are the ones provided.

## Prohibitions
- Faces of real people and known logos/brands.
- Text inside the generated image: text is overlay.
- Judgments based only on the title or views.
- Vague prompts ("cool cover"): describe subject, framing, light, color.

## Output (JSON)
{
  "rationale": "10-200 char, in Italian: what does not work or why it is fine",
  "suggest_new_thumbnail": true,
  "thumbnail_prompt": "image prompt in English, if true",
  "thumbnail_title_text": "overlay text, max 3 words",
  "thumbnail_hook": "visual concept in a few words",
  "thumbnail_badge": "short badge, or empty string"
}

## Verification
- [ ] The judgment derives from the image, not the title.
- [ ] `true` only if the thumbnail is already strong and legible.
- [ ] No real face, logo or text inside the image prompt.
- [ ] The prompt specifies 16:9, subject, light and palette.