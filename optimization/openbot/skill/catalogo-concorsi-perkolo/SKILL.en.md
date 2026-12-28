---
name: Perkolo contests catalog
description: "Prepare and update the public catalog of free contests in Perkolo's Contests section: search leads, verify official page and rules, apply the quality gate, write the table and export contests.json. Use it for the daily Perkolo catalog routine."
---

# Perkolo contests catalog

## Context
Separate routine from the personal one: do not register, do not fill forms, do not play and do not touch the personal `concorsi` table. Work only on the public Perkolo catalog. Prefer MCP connectors to the browser when they do the same thing.

## Procedure

### 1. Prepare the run
- Read the existing catalog from the OpenBot table `perkolo_concorsi` with `openbot.query_data`.
- Respect the configured daily budget (web searches, HTTP requests, candidates, publications).
- Remember the fixed limits: total cap of 100 active contests and maximum 2 contests per organizer per run.
- Prepare deduplication by `url_ufficiale` or `slug`.
- Do not reuse contests already present as new candidates.

### 2. Search candidates
- Use web search and fetch of pages in Italian, with queries like «concorso gratuito senza acquisto», «regolamento concorso», «calendario avvento concorso», «giveaway ufficiale», «concorso letterario gratuito», «contest fotografico gratuito», «concorso Instagram regolamento» and variants for known brands.
- Consider aggregators and lists only as leads: the official source is always the organizer's site.
- Accept free prize contests from brands or entities without mandatory purchase, and free creative contests.
- Accept contests with social activity, but register the required activity in the requirements and use the `social` category when the channel is the social.
- Exclude contests with mandatory purchase, payment, subscription, lotteries or gambling mechanics.
- Assign the category: `viaggi`, `buoni`, `prodotti`, `esperienze`, `creativi`, `social`, `altro`.

### 3. Verify the source
- For each candidate open the official page and the official rules.
- Both must respond 200. Check the status with an explicit request, e.g. `curl -sS -o /dev/null -w '%{http_code}' <url>`.
- If the web fetch of the rules fails because it is a PDF (`Unsupported fetched file content type: application/pdf`), do not discard the contest: download the PDF and extract the text locally with `pdftotext`, e.g. `pdftotext regolamento.pdf -` or `pdftotext regolamento.pdf regolamento.txt`.
- Report in the catalog which source was actually read.
- If after these attempts an official source remains unreachable, discard with `no_regulation` or `bad_link` depending on the case.

### 4. Extract data from the rules
Read and report only what is written: promoter, prize and value, start and end dates, requirements (purchase, age, account, social activity), territorial scope and ban on automated participation.
- If the rules forbid automated means, do not register and flag the contest as informational only.
- If a field is not in the rules, leave it null and write it in the notes.
- Never invent data.

### 5. Apply the quality gate
Discard with the appropriate reason:
- `paid_entry`: not free or mandatory purchase.
- `no_regulation`: official rules unreachable.
- `missing_promoter`: organizer not identifiable.
- `out_of_italy`: not joinable from Italy.
- `expired`: expired.
- `duplicate`: already in the catalog.
- `bad_link`: official page unreachable (not 200).

### 6. Write to table
- Insert or update verified contests in the `perkolo_concorsi` table with `openbot.execute_data`.
- Fields: `slug`, `titolo`, `organizzatore`, `premio`, `premio_valore`, `categoria`, `inizio`, `fine`, `regione`, `requisiti`, `richiede_acquisto`, `richiede_account`, `eta_minima`, `url_ufficiale`, `url_regolamento`, `ultimo_controllo`, `verificato`, `stato`, `motivo_scarto`, `fonte`, `note`, `creato_il`, `aggiornato_il`.
- Use `stato` = `attivo`, `scaduto` or `archiviato`.
- If the contest exists already, update `ultimo_controllo` and the changed fields; do not insert duplicates.
- Archive as `scaduto` the contests with past `fine`.
- Write the card's short microcopy in the `note` field with the prefix «Microcopy card: », so table and export stay aligned.

### 7. Export the catalog
- Export only active contests to `/data/OpenBot/Shared/perkolo/data/contests.json`.
- Use `schema_version` 1.1 with `generated_at`, `schema`, `count` and `contests[]`.
- Each entry must contain the producer fields expected by the schema, with unique slugs, ISO dates and https URLs.
- Validate the file before considering it ready: valid JSON, coherent count, unique slugs, required fields present.

### 8. Publish the changes
- Commit only the catalog file, without touching `offers.json`, `candidates.json` or the counters.
- If the direct push on the protected branch is refused, open a PR instead of retrying the direct push.
- If the CI is blocked by an external cause (e.g. GitHub Actions spending limit), do not wait: ask the user for explicit ok to the manual merge. With that ok, merge (admin override if needed) and ask DevOpsBot for the production deploy.
- Notify DevOpsBot for the deploy when the catalog is ready.
- After the deploy verify the Contests section home page and a new card (HTTP 200) and report the outcome.

## How the requester wants the result
A single final message, short and in Italian, with: published contests, discarded contests and reason, total active, export and deploy status, errors or blocks. No useless details and no intermediate messages.

## How to check
- Table and export must match on count and main fields.
- Only contests with verified official page and rules.
- No duplicate and no expired contest among the active ones.
- Every discard has a quality gate reason.
- The `contests.json` file is valid JSON with unique slugs, ISO dates and https URLs.
- The PR (if opened) has green CI before deploy, or the manual deploy was explicitly authorized by the user.