---
name: Verify promotion links
description: "Verify promotion and freebie links by actually opening the page: confirm the offer exists, discard generic or irrelevant pages, and mark blocked ones as unverified. Use before saving any candidate."
---

# Verify promotion links

## Procedure
1. Start from the candidate with URL, brand, title and type obtained from research.
2. Canonicalize the URL (remove tracking parameters and fragments) and use it as the deduplication key.
3. Open the URL with a real HTTP request to the page: do not trust the search snippet alone, because it may describe an expired or different offer from the published one.
4. Make one request per domain at a time, with a 2-5 second pause, and respect robots.txt.
5. Follow redirects and note the final status and final URL.
6. Interpret the status: 200 → continue; 404/410 → discard; 429, captcha, block or timeout → do not bypass, mark `source_unverified` with low `confidence` or discard, and report the block.
7. Check the final URL: it must be the promo page, not a homepage, login, account area or generic category page.
8. Read the page content: verify the offer is really there (product, price or freebie, conditions, shipping, expiry, usability from Italy). A 200 with "not found" or irrelevant content is a soft-404: discard.
9. If the promo is present and valid, build the Offer + CashbackDetails record (`cashback_details` nested) using only data read from the page.
10. Unverifiable field → `null` + low `confidence`; never invent data, prices or links. Allowed `notes_flags`: `price_to_verify`, `manual_review`, `shipping_risk_low`, `source_unverified`, `trial_renewal`.
11. Before saving, search the shared OpenBot DB for the same `source_id`, canonical URL or brand+title+type; if it exists, skip, or update only with better verified data, so a second run creates no duplicates.
12. Save in the il progetto candidates table if it exists, otherwise create only `progetto_candidates` with the record fields plus `candidate_id`, `source_id`, `run_id`, `saved_at`. Do not modify or delete other tables.
13. Do not set batch-assigned fields: `id`, `slug`, `status`, `published_at`, `archived_at`, `created_at`, `updated_at`.
14. Do not write `data/offers.json`, do not publish and do not modify the site.

## Exclusions
- Discard contests and draws, cashback under 100%, discounts and coupons, expired or Italy-unusable offers, and duplicates.
- If provider, search, browser or DB are missing or in error, do not save partial results: report and stop.
- No purchases, sign-ups, payments or form submissions; no personal data.

## Expected result
- Only verified candidates saved in the DB; every discard with URL and reason.
- Chat report in Italian, concise, max 15 lines: date, provider used, HTTP requests and web searches vs budget, found/valid/duplicate/discarded/errors, physical/digital/100% cashback, table and `run_id`, blocks. If nothing found, one line with 0 offers and the reason.

## Verification
- Every saved record has final URL 200, promo page and offer actually present.
- No field filled without having been read; unverifiable ones are `null` with low confidence.
- A second run on the same day produces zero duplicates.
- The report shows the budget actually used and every block encountered.
