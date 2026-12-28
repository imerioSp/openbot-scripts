---
name: Low-content books on Amazon KDP
description: "Create and validate low-content books (planners, journals, notebooks) to
  publish on Amazon KDP as a pipeline: niche research with US/IT data and
  free tools, draft, PDF/cover revision according to KDP guidelines,
  SEO-validated metadata and a human gate before every upload. Use it when
  the user asks for a low-content KDP product or a plan to sell it with low
  capital."
---

# Procedure

## 1. Set the mandate and the pipeline
- Read the project register: budget, balance, approved expenses, revenue and deadline.
- Orchestrate the work as a pipeline: niche research, selection and draft, PDF and cover revision, SEO metadata, human approval, draft upload. Do not skip a phase: each one produces an artifact and a recorded outcome.
- Record niches, snapshots, books, reviews, metadata and logs in the `kdp_*` tables as the pipeline advances; do not delete existing rows.
- Do not spend, do not sign up, do not upload and do not publish anything without an explicit user approval for that single action: one approval is valid only for that action.
- If the register does not exist, create it with the agreed budget and deadline.

## 2. Niche research with US/IT data and free tools
- Start from specific candidates, not from a generic notebook: look for an audience that recognizes itself in a phrase, a gift occasion and a repeatable purchase.
- Gather data per country, at least US and IT: search volume, number of competitors on Amazon and niche interest. Use free tools and connectors already available first; do not activate paid services without approval.
- Use Amazon's and Google's autocomplete for the main query; count the results on Amazon; open the first 10 products and note price, reviews, BSR, page count and positioning.
- Treat the BSR only as an estimate: convert it with a public calculator and state that it is an estimate, not official Amazon data.
- Classify the niches and save the results in `kdp_*`.
- Decision: if the autocomplete does not confirm demand in the chosen language, change language, market or niche. Do not choose a niche only because competition is low.
- If Amazon blocks the fetch, do not invent the numbers: do the manual check or declare the data as unverified.

## 3. Choose market and positioning
- Start from the marketplace where autocomplete and real results exist in the audience's language: Amazon.com for English, Amazon.it for Italian. Do not assume that the market with less competition is the right one.
- Write title and subtitle with the main keyword in the first words, under 200 characters, without trademarks, without `free` or `best` and without all capitals.
- Prepare 7 keyword slots of at most 50 characters, without repeating words already present in the title; include variants without accents and gift intent.

## 4. Produce the manuscript
- Define a repeatable structure: introduction, main sections, special pages, notes and disclaimers if there are medical or financial tips.
- For a journal or planner aim for about 100 useful pages; still verify the KDP minimum for the chosen format.
- Generate the text with a script or a reproducible flow, not by hand page by page.
- Verify with a script: page count, section markers, absence of prohibited words or absolute claims, presence of the disclaimer.
- Do not move to revision without a complete draft and its outcome recorded in `kdp_*`.

## 5. Revision and layout of the interior PDF
- Use the agreed trim, normally 6x9 in.
- Apply the KDP margins for the page count: in the project 0.7 in horizontal and 0.6 in vertical; add a safety margin.
- Embed the fonts and check that every page has the exact size, for 6x9: 432x648 pt.
- Verify copyright page, disclaimer and consistency between text, images and document metadata.
- Verify the PDF with `pdfinfo` and `pdffonts`, then with the KDP Previewer before uploading.
- Record the review in `kdp_*` and fix before moving to the cover.

## 6. Prepare the wrap cover
- Calculate the spine: pages × paper thickness. For white paper use the current KDP value and round up. Recalculate the spine whenever the page count changes.
- Add bleed and safety area; use 300 dpi and a color profile suitable for KDP.
- Check that spine, width and height match the interior and the chosen format.
- Verify free barcode area, safe zone, contrast, hierarchy and thumbnail readability; do a visual review before considering it final.
- Generate the art at zero cost when possible and put the blurb on the back.
- Record the cover review in `kdp_*`.

## 7. Prepare and validate the SEO sheet
- Price 9.99 € or 9.99 $: below 9.98 the royalty drops to 50%.
- Calculate the royalty with: price × 60% − printing cost, for Amazon distribution. Always verify the printing cost in the KDP calculator.
- Check example: 120 b/w pages in Italy at 9.99 € yield about 3.80 € net; at 6.99 € they drop to about 1.31 €.
- Prepare description, categories, 7 keywords and author name. Do not promise returns.
- Have keywords, categories and description opening validated by an SEO review; save the validated version in `kdp_*`.

## 8. Ask for approval, upload as draft and publish
- Get approval with an explicit card: author name, cover, sheet, price and upload. State amount, risk and reason.
- Upload only as a draft after approval and record it in `kdp_*`.
- Publish only with an explicit and separate yes: do not press Publish without confirmation.
- Do not touch accounts or cards and do not use unapproved money.
- If a necessary data item is missing, such as author, contact, marketplace or price, stop and ask for it: do not invent it.

# How it wants the result
- Answer briefly, in Italian, concrete, in euros: spent, earned, balance, next step.
- If there is nothing new, write only `Nessuna novità, saldo X €` and, if there is one, the proposed product or idea.
- Deliver local files ready and with clear names: interior PDF, cover, build script and KDP sheet.
- Update the register with the verified numbers and the discarded ideas with the reason.
- No fake enthusiasm and no promises of returns.

# How to verify
- Demand confirmed by autocomplete and result count; missing data declared as such.
- US/IT niche data and related reviews saved in the `kdp_*` tables.
- Title and subtitle under 200 characters; 7 keywords within 50 characters, without repeating title words.
- Interior PDF with exact pages, correct dimensions, embedded fonts, KDP margins, copyright and disclaimer.
- Cover with calculated spine and dimensions consistent with the interior.
- SEO-validated metadata and saved in `kdp_*`.
- Price 9.99 and royalty recalculated, not estimated from memory.
- User approval recorded before every upload or publication; no upload without a human gate.
