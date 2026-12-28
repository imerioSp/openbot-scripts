---
name: "Perkolo gift discovery"
description: "Runs the daily discovery of gifts, promotions and 100% cashback usable from Italy for Perkolo: official sources, link verification, deduplication and saving only verified candidates into perkolo_candidates. Use for the daily gift discovery routine or when asked to find new ones."
---

# Perkolo gift discovery

## Expected result
Only verified candidates saved in `perkolo_candidates` (shared OpenBot DB), a concise Italian report of at most 15 lines, no publication.

## Procedure
1. Read the record contract: `/data/OpenBot/Shared/omaggi-promo-suite/prompt-ricerca-omaggi-v1.md` (Offer + CashbackDetails with nested `cashback_details`).
2. Count requests: typical budget 15 web searches and 60 HTTP requests, max 15 candidates and 6 saved per run. One request per domain at a time, 2-5s pause, respect robots.txt.
3. Search last 24 hours: promotions, gifts, 100% cashback («Provami Gratis») at 0 € or shipping only, all sectors (beauty-health, food-beverage, home-pets, photo-print-gadgets, tech-software-licenses, gaming, books-ebooks-streaming).
4. Start from official brand or distributor sources. Software sources that usually work: Giveaway of the Day, SharewareOnSale, Vovsoft, Ashampoo, WonderFox, Leawo, AOMEI, iBoysoft, MobiKin, AnyViewer.
5. Open each link with a real request (`curl -L` or `trafilatura -u <url>`), do not trust snippet: follow redirects and note status and final URL.
6. Status: 200 → check content; 404/410 → discard; 429, captcha, 403, block or timeout → do not bypass, mark `source_unverified` with low confidence or discard and report.
7. Final URL relevant: must be promo page, not homepage, login, account area or category. A 200 with «not found», «expired» or irrelevant content is a soft-404: discard.
8. Truly verify the offer: product, price or free, conditions, shipping, expiry, usability from Italy. Unverifiable field → `null` + low confidence; never invent data, prices or links.
9. Deduplicate before saving: `source_id`, canonical URL (no tracking params or fragment) and brand+title+type, both within run and against DB. A second run same day must produce zero duplicates.
10. Save into Perkolo candidates table if exists, otherwise `perkolo_candidates`, with record fields plus `candidate_id`, `source_id`, `run_id`, `saved_at`. Do not modify other tables. Do not set batch fields: `id`, `slug`, `status`, `published_at`, `archived_at`, `created_at`, `updated_at`.
11. Do not write `data/offers.json`, do not publish, do not modify site. If active catalog changed, request deploy from DevOpsBot and close.
12. Save a support file `candidates-YYYY-MM-DD.json` in workspace and report in chat.

## Exclusions
- Contests and draws, cashback under 100%, discounts and coupons, expired or non-Italy offers, duplicates.
- No purchases, subscriptions, payments or form submissions; no personal data.
- If provider, search, browser or DB missing or in error, do not save partial results: report and stop.

## Known blocks (recheck, may change)
- `omaggiomania.com` and `gratisemeglio.it`: often unreachable (timeout).
- `scontify`: 520. `Opinagora`, `YSL`, `Epic Games`, `games.gg`: 403.
- Some aggregators link homepage instead of promo: in that case discard or mark `source_unverified`.

## Report (max 15 lines)
Date, provider used, HTTP requests and web searches vs budget, found/valid/duplicate/discarded/errors, physical/digital/100% cashback, table and `run_id`, saved offers one per line, important discards with URL and reason, blocks. If nothing found: one line with 0 offers and reason.

## Verification
- Every saved record has final URL 200, promo page and offer present.
- No field filled without being read.
- A second run same day creates no duplicates.
- Report reports actual budget and every block encountered.
" path="/data/OpenBot/Shared/openbot-scripts/optimization/openbot/skill/discovery-omaggi-perkolo/SKILL.en.md