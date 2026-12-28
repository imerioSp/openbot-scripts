---
name: webapp idea research
description: Procedure for finding and evaluating small and feasible product
  ideas (website, Android/iOS app, or both, including games). Use it
  when you need to propose new ideas with sources, recommended form, and first
  validation step.
---

# Webapp idea research

## Goal
Propose a few concrete, non-duplicated ideas, with proof of demand.

## Procedure
0. **Target and format before searching**: if they are not already clear, ask in a single question who the idea serves (e.g. private individuals, hobbyists, young people) and in what form (site, Android/iOS app, or both). Do not propose generic ideas or repeat the search hoping it works out: without target and format, every idea is a shot in the dark.
1. **Constraints**: 1 person + AI agents, a few weeks, no large capital/licenses/sensitive data.
2. **Scan**: search for real problems (communities, trends, forums) and demand signals; note sources. Always include also games for mobile and web apps as a valid category to evaluate, together with other types of product.
   - **gtfa**: when validating demand with gtfa, always use `--geo IT` (or the target market) and `--json`, saving date and window; without geography and format the results are not reproducible.
   - **Numbers**: values are 0-100 relative, not absolute counts, and two snapshots are comparable only with `--calibrate`, because different scales and samples deceive.
   - **Status**: read `status` and `warnings`; low-sample gaps are not zeros.
   - **Requests**: cache and space out calls, because `relatedQueries` may hit rate limits; if it happens, retry later instead of concluding there is no interest.
   - **Cross-check**: verify with YouTube/TikTok/Spotify, because gtfa tells the how much, not the why, and it is only a first signal.
3. **Filter**: not crowded niche, clear pain, who would pay.
4. **Idea card**: problem, target, competitors/prices, revenue model, difficulty, first validation step. For each idea indicate whether it makes sense as a site, as an Android/iOS app, or both, with the why: do not limit yourself to web apps because mobile products must be evaluated the same way.
5. **Direction before insisting**: if the user rejects two rounds of ideas in a row (or says "I don't like any of them"), stop listing and ask a single question about the direction (e.g. A) tool for professionals B) simple game C) local service D) editorial content E) other), then start from that. Keep track of tastes already expressed (not crowded niches, no podcasts, no KDP/Excel on Gumroad) without making them repeat the same exclusions.
6. **Deduplicate**: compare with archive/already proposed ideas.
   - **Archive status**: do not set an idea to «discarded» based solely on another agent's opinion evaluating it: their rejection is an assessment, the decision belongs to the user, so leave the Status on «idea» and ask for confirmation. Update the archive only after the user's explicit answer and, if the idea changes, restore the previous Status instead of duplicating the row.
   - **Short or ambiguous answers**: if the user answers with few words or typos (e.g. «No sc a rta»), ask in one line what they mean before touching the Status: do not deduce a cancellation from a «No».

## Output
- Max 3 ideas, one card each, with sources.

## Verification
- No invented numbers; source for every key claim.
- First validation step small and feasible.
- Every idea declares the recommended form (site, app, or both) and justifies it.