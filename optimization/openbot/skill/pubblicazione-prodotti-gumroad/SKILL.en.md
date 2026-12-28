---
name: Gumroad product publishing
description: "Publishes and updates digital products on Gumroad: product creation via API, cover, EUR currency, discount codes, multilingual pages, SEO optimization, and resumption after the daily limit. Use it when a digital product needs to go online on Gumroad or when an existing listing needs to be improved."
---

## Procedure

1. **Prepare the materials**: product files, 16:9 cover (minimum 1280x720, better 1920x1080, PNG/JPEG under 50 MB) and a separate square 600x600 thumbnail. Big text, maximum 3 elements, readable at thumbnail size. In product Excel files use the comma as the argument separator in formulas (e.g. `=SOMMA(A1:A10)`), not the semicolon: it is Excel's standard syntax and some spreadsheet versions do not compute formulas with the semicolon.
2. **Generate the cover** with `tools.generate_image` and the `gemini-nano-banana-3` model (0 OpenBot credits). Avoid pay-per-use gateways because they charge credits for every image. Verify with OCR that the text is correct before uploading it: a wrong title on the cover is immediately visible in the storefront.
3. **Create the product via the Gumroad API**: name, price, description, file. Set the product currency to **EUR**, otherwise the JSON-LD declares USD and search engines show a price different from the real one.
4. **Upload the file and cover via API**, then verify they are attached. The square thumbnail can only be set from the dashboard: flag it as a manual step, because the API does not expose it.
5. **Create discount codes via API** (percentage, validity window, usage limit) and state the conditions in the text. A user approval is only valid for that action: ask again before spending, subscribing, or publishing.
6. **Publish** and retrieve the `/l/<permalink>` link. Verify the page read-only: title, meta description, `og:image:alt`, `Offer` in the JSON-LD, canonical.
7. **Multilingual**: publish one page per language only if the title, description, and file are translated; otherwise avoid nearly identical listings, which end up as duplicates and do not rank.
8. **Optimize the listing**: primary keyword at the start of the title (about 60 visible characters on Google), first 160 characters as meta description, sections with keywords, FAQ, specific tags, descriptive image file name. Keep the "What this is not" section at the bottom, because it is trust and not SEO.
9. **Customer communications (draft only)**: if needed, prepare drafts in Brevo via Composio for product emails, contacts, or newsletters (receipts, notices, news). Do not send emails, campaigns, or SMS without the user's explicit OK.

## Daily limit and resumption

Gumroad limits new products per account per day. Before a batch:
1. Count the products already published today and how many are left.
2. Publish only up to the limit. Do not force it with different accounts or duplicates.
3. Write the queue in `gumroad-coda.md` in the workspace: name, file, price, language, status, reason.
4. On resumption, read the queue, verify on Gumroad which products already exist (by name and permalink), and continue only with the missing ones. Do not recreate an already published product.
5. Report: published, still queued, next useful time.

## How it wants the result

- Direct product link, price in EUR, attachments, active promo with conditions.
- No unapproved spending; report per euro: spent, earned, balance, and next step.
- No promises of return: only verified numbers.

## Verification

- Open the page: correct price and currency, cover visible, files downloadable, discount code applicable.
- Open the attached Excel files and check that the formulas compute: argument separator with the comma.
- Check that the JSON-LD `Offer` is in EUR and that canonical and `og:url` point to the correct permalink.
- Check the cover crop at thumbnail size.
- Check that every product in the queue has a status and that no product was created twice.