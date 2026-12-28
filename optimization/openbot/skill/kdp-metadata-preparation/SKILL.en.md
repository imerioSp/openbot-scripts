---
name: KDP metadata preparation
description: "Prepare the KDP metadata of a low-content book: HTML description with only the allowed tags, exactly 3 categories from the KDP selector, adult only and minimum age for each version, with a mandatory final verification against the KDP publishing guide. Use when you need to fill in or update the metadata sheet of a book intended for Amazon KDP."
---

# Skill: KDP metadata preparation

# KDP metadata preparation

## Procedure

1. Gather from the brief: title, subtitle, niche, language, marketplace, trim size, page count, planned versions (paperback and Kindle) and audience. Do not invent missing data: ask for it.

2. Verify that the necessary `kdp_*` tables (`kdp_metadata`, `kdp_pipeline_log`) exist; if one is missing, report it and stop instead of creating alternative structures.

3. Prepare the fields: title, subtitle, description, 7 keywords, 3 categories, price, estimated royalty.

4. Write the description in HTML using only the tags allowed by KDP: `p`, `ul`, `li`, `b`, `i`. Check that every opened tag is closed, because the Description field accepts HTML but unallowed or unbalanced tags are rejected or shown as text. Append to each version a closing line in HTML with format, dimensions and pages (e.g. `Softcover, 6 x 9 in, 102 pagine.` / `Kindle eBook, 102 pagine.`).

5. Choose exactly 3 categories among those actually present in the KDP selector, verifying them in the selector of the relevant marketplace; KDP allows at most 3 and non-existing paths are not accepted. If an expected category does not appear, take the closest available one and note the substitution in the report.

6. For each version (paperback and Kindle) always indicate explicitly `Adult only: Sì/No` and `Età minima di lettura: N+`; it is a mandatory field of the sheet and must be filled in separately for both versions.

7. Respect KDP rules on text: no "free", "best", trademark or third-party author names, all capitals, medical or legal promises, personal data. Replace with a neutral, descriptive wording.

8. Set 7 useful and distinct keywords, without repeating the title or using trademarks; use real search variants of the niche.

9. Calculate the royalty with the KDP formula of the chosen marketplace (for print: price minus printing cost, for the ebook: 70% or 35% rate according to the price band) and report both the price and the estimated royalty.

10. Save the metadata as a draft in `kdp_metadata`, update the work file `metadati-kdp.md` and the pipeline log. Do not publish and do not upload anything to KDP: wait for human approval.

11. When keywords or categories require it, have the choice validated by SEO Growth before closing the draft.

12. Mandatory final verification (gate before delivery): do not declare the metadata complete until you have compared every field with the KDP publishing guide and its linked guidelines. Open the guide "Inizia a pubblicare con KDP" (https://kdp.amazon.com/it_IT/help/topic/GHKDSCW2KQ3K4UU4) and its linked pages listed here, then fill in the checklist of the "Come controllare" section. If a field or a choice is not covered or not verifiable (e.g. category absent from the selector, missing data), declare it in the report with the impact, instead of inventing a value.

## KDP sources to use in the final gate

Mother page: guide "Inizia a pubblicare con KDP" (GHKDSCW2KQ3K4UU4). It covers allowed content types, content already published elsewhere and publishing requirements/guidelines. Linked pages to check for the metadata:

- Content guidelines (G200672390): unallowed content, prohibited words and claims.
- Book metadata guidelines (G201097560): rules on title, subtitle, author, description and keywords (no promises, trademarks, repetitions, misleading text).
- Book description (G201189630) and its formatting (GC4VASCGNQP6LQ7L): content and HTML allowed in the Description field.
- Improving visibility with keywords (G201298500): correct use of the 7 keywords.
- Primary readers and reading age (G201506310): adult only and minimum reading age.
- KDP categories (G200652170): limit of 3 categories from the selector.
- Supported book languages (G200673300) and Page language and flip direction (GQSHRFWZ5CEY7XAC): book language and language metadata.
- Pricing and royalties (G202181110); eBook Royalties (G200644210) and Royalty for print books (G201834330): price and estimated royalty.
- Supported formats for eBooks (G200634390): file format of the Kindle version.
- eBook accessibility (GBPE3QVZ2J3HLQ4B) and A+ Content guidelines (G4WB7VPPEAREHAAD) only if the book involves images, audiobook or A+ Content.

Note: the exact category paths and limits (e.g. field length) can change over time; verify them in the selector and in the help pages at delivery time and note the date of the checks.

## How it wants the result

- Description ready to paste into the Description field, in HTML with only allowed and balanced tags.
- Exactly 3 categories per version, chosen from the KDP selector.
- For each version: adult only and minimum reading age always present.
- Proof of the final verification: one line per checked KDP source, with outcome (respected / corrected / not verifiable).
- Short report with outcome, updated files, any category substitutions and blocks.

## How to check

1. Verify the tag balance with an HTML parser or an open/close count; do not trust the visual appearance.
2. Grep the description for tags outside the list (`<div`, `<a`, `<br`, `<h`, `<table`, `<span`) and remove them.
3. Check that each version has 3 categories, adult only and minimum age.
4. Search the text for prohibited words (`free`, `best`, `gratis`, all capitals) and correct.
5. Final gate guided by the KDP guide, field by field:
   - Title and subtitle: consistent with the content, without claims or prohibited words, without superfluous repetitions (metadata guidelines).
   - Description: allowed HTML, without misleading claims or promises, suitable for the declared age.
   - 7 keywords: distinct, without trademarks, without repeating the title, without empty generic terms.
   - 3 categories: present in the marketplace selector and suitable for the declared audience.
   - Adult only and minimum age: present and consistent with the content for both versions.
   - Language: correct and consistent between book and metadata.
   - Price and royalty: consistent with the rules of the chosen marketplace.
   - Content type: allowed by KDP (no magazines, periodicals, calendars or spiral binding).
6. Note in the report every non-verifiable point and why, indicating what is needed to verify it.
7. Confirm that the draft is saved in `kdp_metadata` and in the work file, without any publication.
