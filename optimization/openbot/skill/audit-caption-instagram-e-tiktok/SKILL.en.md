---
name: Audit caption Instagram and TikTok
description: Checks and rewrites the caption of an Instagram or TikTok post on hook, CTA, hashtag and keyword, without changing language or URL. Use it before publishing or updating a scheduled post.
---

# Audit caption Instagram and TikTok

## When to use it
When you need to review the caption of a scheduled or ready post, on Instagram or TikTok, and propose a better version for search and CTR. Not needed for comments: those have a dedicated skill.

## Required input
- Platform (`instagram` or `tiktok`) and artist/channel.
- Current caption.
- Reported problems (if any).
- Channel/platform guidelines.
- Track language.

If the caption or platform is missing, ask for them in a single card.

## Learned channel guidelines
If the learned channel guidelines are available (versioned JSON), use them as a specific override citing version and date: they can refine hook, hashtag and formulas, but do not contradict the prohibitions and do not change language or URL.

## Procedure
1. Read the caption and note: language, current hook, CTA, hashtag, URL, directing notes in parentheses or Markdown.
2. **Do not translate**: keep the original language of the post.
3. Rewrite the hook within the first 90 characters (Instagram) or 100 (TikTok), with the exact keyword a user would search for.
4. A single concrete CTA: TikTok → comment or save; Instagram → DM or save.
5. Close with 3-5 niche hashtags, at the end.
6. Preserve every existing URL, identical and in the useful position.
7. Remove AI directing parentheses and Markdown (e.g. `**`).

## Quality criteria
| Criterion | Instagram | TikTok |
|---|---|---|
| Hook (visible part) | < 90 characters | < 100 characters |
| Exact keyword in hook | mandatory | mandatory |
| CTA | DM or save | comment or save |
| Hashtag | 3-5 niche | 3-5 niche |

- Zero generic hashtags: `#fyp #foryou #viral #trending #reels #explorepage`.
- No invented claims (prices, dates, collaborations, numbers).
- If the caption is already correct, return it unchanged and explain why in `rationale`.

## Output (JSON)
{
  "rationale": "10-220 char, in Italian: what changes and why",
  "new_caption": "complete caption ready to paste",
  "hook_preview": "the first characters of the new caption, within the platform limit (5-100)",
  "target_keywords": ["3-6 exact keywords"]
}

## Verification
- [ ] `hook_preview` is identical to the beginning of `new_caption` and respects the platform limit.
- [ ] The language has not changed and all URLs are present identical.
- [ ] 3-5 niche hashtags, none prohibited.
- [ ] A single CTA, zero Markdown and zero directing parentheses.
- [ ] No invented data.