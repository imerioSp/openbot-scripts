---
name: Verify flea markets
description: Verify and integrate listings of second-hand and vintage flea markets into the MercatinoVintage database. Use when the user pastes flea markets and asks whether they are already in the database, whether they can be integrated, or whether they should be discarded.
---

# Verify flea markets

## Expected outcome

For each flea market in the list: explicitly state whether it is already in the database, whether it is a new verified one, or why it should be discarded. Only verified records enter the database; an unconfirmed market is not presented as certain.

## Flow

1. **Check rules and schema.** Read `/data/OpenBot/Shared/MercatinoVintage-schema-record-checklist-verifica.md` and contract v2 `/data/OpenBot/Shared/MercatinoVintage-contratto-v2-italia-2026-12-14.md`. Confirm the database structure in `/data/OpenBot/Shared/MercatinoVintage-raccolta/`: `record/` (one JSON per market), `giri/` (outcome of each run), `export/`, `stato.json`, `CHANGELOG.md`.
2. **Normalize the list.** For each market derive name, municipality and province (if missing, report it), date or recurrence, hours, address/area and declared source. Do not guess missing fields.
3. **Compare with the database.** Match by name + municipality/province, not by name alone. For existing matches compare date, location, hours, source and status; report discrepancies and conflicts without overwriting correct data. For new ones, verify against a primary source (municipality, Pro Loco, organizer) the three things: date, location, hours. Only social or aggregator: `non_confermato`. Conflict between sources: `da_riconfermare`. A record without verification stays `non_confermato` and is not published.
4. **Write the records.** Schema v2, one JSON per new or updated market in `record/`, an entry in `giri/` for the run outcome, an entry in `storia` for each change (who, when, what) and a row in `CHANGELOG.md`. If not new, update only what verification justifies.
5. **Close with the summary.** Found, verified, discarded and why; new records added; open discrepancies; unchecked fields. Clearly state what could not be verified.

## Constraints

- Do not publish, modify the site, contact organizers or third parties, fill in forms, spend or buy.
- No aggressive scraping or bypassing blocks or captchas: stop and report.
- Before a new province, follow the province order in `/data/OpenBot/Shared/MercatinoVintage-slice0/sito/src/lib/regioni.ts`, one province per run.
- Recheck within 7 days and 48 hours before the event, as per verification rules.

## Success verification

Reread the written files, validate the v2 schema of new records, count records before and after and compare the summary with the CHANGELOG rows. If a file does not check out, fix it before delivering.
