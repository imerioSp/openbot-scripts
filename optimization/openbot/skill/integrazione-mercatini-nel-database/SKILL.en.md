---
name: Integrating flea markets into the database
description: "Integrate into the MercatinoVintage database a received list of flea
  markets: check whether they are already present, compare the saved records, verify
  the new ones on primary sources, geocode the coordinates with Nominatim and write
  schema v2 records with an entry in the CHANGELOG. Use it when flea markets arrive
  to be added or verified."
---

# Integrating flea markets into the database

## Procedure

1. **Normalize the input.** Gather the markets from the list (attached JSON or text) into a list of candidates with name, town, dates, hours and declared source. Do not trust the status fields: they are statements from the sender, not verifications.

2. **Search each one in the database first.** For each candidate search in `record/mv-*.json` by name, then by town, then by id. Many are already present: also try name variants (with and without article, different commercial name).
   - Rule: searching by exact name alone is not enough, because the same event is saved under a different name → widen to town and slug. The `id` inside the file may differ from the file name: compare the `id` field, not only the file name.

3. **Compare with the saved record.** Open the record found and compare `stato_verifica`, dates, hours and source with what was received. Classify each candidate: already present and consistent, present with discrepancy, new.
   - Rule: never downgrade a confirmed record just because an attachment lists it as not confirmed → the saved record with a primary source is worth more than the attachment; annotate the conflict and leave the status unchanged.
   - Rule: if hours are discordant between sources, flag the discrepancy and use `da_riconfermare`, without choosing silently.

4. **Verify the new ones on a primary source.** Look for the town's page, the Pro Loco's or the organizer's. With only social media or aggregators the record stays `non_confermato` and is not publishable. If the site blocks, errors out or is unreachable, annotate it and move on without bypassing blocks or captchas.

5. **Three-way verification.** On one primary page, date, location and hours must match. If one of the three is missing or discordant, set `da_riconfermare` and write in the notes what does not add up.

6. **Assess the exceptions.** Exclude with a stated reason past editions, suspended fairs, fixed shops and seasonal markets without a calendar. For multi-day fairs report the range and differentiated hours if published.

7. **Write or update the record.** Use the v2 schema and the file name `mv-<PROVINCIA>-<istat_comune>-<slug>.json`. First read the existing file in full.
   - Rule: editing by string replacement fails if the old text does not match exactly, spaces and indentation included → read the actual content or rewrite the complete JSON and validate it.

8. **Geocode the coordinates when the integration requires them.** Try the script on 20 records first and check the outcome, then launch the full round.
   - Rule: respect Nominatim's rate limit, 1.1 s between requests, with an identifiable User-Agent → faster requests get blocked.
   - Rule: classify each result by precision: area or address (place, street, square) or town centroid. The centroid indicates the town, not the market's location.
   - Rule: before using an area result check it: the town name must appear in the result, the distance from the town centre must be plausible and, when in doubt, a reverse query must show the same place. An ambiguous place name (several squares with the same name) without confirmation is discarded.
   - Rule: integrate into the records only area or address coordinates, and only after the user's choice; never the centroid alone, unless explicitly chosen. Every `geo` has `fonte`, `verificato_il` and an entry in `storia`, so it can be undone per single record.
   - Save the geocoded export in `/data/OpenBot/Shared/MercatinoVintage-raccolta/export/` and report the counts: geocoded, already present, not found, integrated, discarded with reason.

9. **Update the CHANGELOG.** One entry per new or modified record: file, what changed, source used.

10. **Do not deploy and do not publish.** Write only in the project workspace, never on the site.

11. **Close with the table.** `Nel db?` table with one row per market received: market, yes/no, id or `nuovo`, detail (status, dates, hours, discrepancies). Below, a numerical summary and a list of the newly integrated ones.

## How the result should look

- First line: how many are already in the database and how many are new.
- Complete `Nel db?` table for all candidates, including the excluded ones.
- For the new ones: valid schema v2 record and CHANGELOG entry, with primary source and `verificato_il`.
- Coordinates: in the records only the precise ones (area or address); the complete geocoded export stays in `/data/OpenBot/Shared/MercatinoVintage-raccolta/export/` with the counts of geocoded, already present and not found.
- Concise tone, in Italian, with statuses in backticks.
- A read-only verification writes no files; if the user asks to add, write the record and the CHANGELOG.

## Check

- Every new record validates the v2 schema.
- Every `confermato` record has a primary URL source, `verificato_da` and `verificato_il`.
- No already confirmed record has been downgraded.
- Every record with coordinates has a precise location (area or address, verified), not a town centroid, unless explicitly chosen by the user; every `geo` has `fonte` and `verificato_il`.
- The geocoded export is in the shared folder and the counts are reported.
- Every candidate appears in the table, with outcome and reason.
- No existing file has been overwritten without comparison.
- CHANGELOG updated and no deploy performed.
