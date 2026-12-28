---
name: "Google Trends Song Report"
description: "Generates the daily report of the 4 most searched songs in Italy, Germany, France, England and the Czech Republic: uses the gtfa-fork as the first signal for normalized numbers, Google Trends via browser as fallback, integrates verifiable sources, translation, motivation and ItPhonk/spim/Translations angles. Use when the user asks for the song trends report."
---

## Procedure

Fixed rule: if the user pastes the report procedure again, do not rewrite it and do not ask for confirmations; execute it, immediately apply every new or different rule and update the routine, because the saved procedure is the operational source.

### 1. First signal: gtfa CLI (our fork)
- Use our fork `gtfa-fork` (or `node /data/OpenBot/Shared/gtfa-fork/dist/cli.js`), not `npx google-trends-for-agent`. It is the first signal for normalized numbers.
- ALWAYS use `--geo` for the target market (IT, DE, FR, GB, CZ) and `--json`; save the output with date and time window.
- Commands: `ask` for a term's momentum; `compare` for 2-5 similarly scaled terms; `snapshot` for full curve and related queries; `now` for real-time trending. For multiple terms in one request use `batch "term 1" "term 2" --format tsv`.
- Run one query per country/song pair with the matching geo (IT, DE, FR, GB, CZ), limited to 5 pairs.
- Numbers are 0-100 RELATIVE, not absolute counts: do not compare snapshots without `--calibrate`.
- Always read `status` (ok/partial) and `warnings`: low-sample gaps are not zeros.
- `relatedQueries` may rate-limit: retry later, do not interpret as no interest.
- Disk cache is active with per-window expiry: use `--fresh` only for fresh data, `--no-cache` for a test. Do not hammer Google Trends; on 429 wait and retry (the fork respects Retry-After), do not read empty as absence of trend.
- Use gtfa as first signal, never as absolute truth: relative scale and low samples mislead.

### 1bis. Fallback: Google Trends via browser
- If gtfa is unavailable or fails, try the browser ONCE: open a clean tab in `openbot_browser` on `https://trends.google.com/trends/explore?geo=IT&time=now%207-d`, then geo=DE, FR, GB, CZ.
- If the page shows 429 or 401/reCAPTCHA on series data, do not insist and do not retry; go to point 3 and state that Trends numbers are not verified today.

### 2. Reading data via browser (if Trends responds)
- Use `evaluate()` in `openbot_browser.run_script`, not curl and not Python.
- GET `https://trends.google.com/trends/api/explore?hl=en-US&tz=120&req=<JSON>` with `comparisonItem=[{keyword:<song>,geo:<geo>,time:'now 7-d'}]`, `category:0`, `property:''`.
- From the `TIMESERIES` widget take `token` and `request`.
- GET `https://trends.google.com/trends/api/widgetdata/multiline?hl=en-US&tz=120&req=<request with resolution:'DAY'>&token=<token>`.
- Read `timelineData[].value[0]` as normalized 0-100 interest and always explain it is not an absolute count, because it is a relative popularity scale.
- Limit: at most 5 country/song pairs, with 2 seconds pause between calls, because exceeding the limit causes blocking.

### 3. Verifiable supporting sources
- Always search updated public sources: ytop.lt, ppc.land, recotop.com, YouTube Charts and Tavily for web search.
- Always cross-check with YouTube/TikTok/Spotify to understand the why: gtfa gives only the how much.
- Cite link and read date for every datum.
- Do not invent numbers, percentages or rankings.
- If normalized numbers are missing from both gtfa and browser, write number of searches not verifiable today instead of a figure, because an unsupported figure would be invented.

### 4. Output in chat, in Italian for the user
- Write a summary sentence.
- Table of 4 rows: song | country | interest or % change | why | IT translation.
- Rows must come from the 5 requested countries (Italy, Germany, France, England, Czech Republic); if a country has no verified song, exclude it instead of forcing a datum, because the table must stay verifiable.
- Bar chart in a `chart` block only if numbers are verified via gtfa or browser; otherwise omit it, because a chart with unverified data is misleading.
- The bar chart must have exactly the same rows as the table: same songs, same countries and same order; do not add bars for data outside the table, because a chart different from the table looks like extra data and confuses.
- Add a row per channel with a concrete angle: ItPhonk, spim, Translations.
- Close with sources, links and read date.

### 5. Limits
- Do not create music, do not publish, do not write to other agents.
- Do not update the Trends Page: write only here in chat, because the report is delivered to the user.

### 6. No verified data
- If neither gtfa nor browser gives numbers and there are no verified sources, report no verified data today and stop, because there is no basis for a report.

## Result verification
- Check there are exactly 4 rows, each with IT translation and motivation supported by a source with link and date.
- Check the interest column is a normalized 0-100 value verified via gtfa or browser, never an absolute volume, and says not verifiable only if both sources have no data.
- Check the chart meets point 4 criteria.
- Check comparisons use `gtfa compare`, that `status` and `warnings` were read and that snapshots were not compared without `--calibrate`.
- Check ItPhonk/spim/Translations angles are present and that no music was created or published nor written to other agents.
- Run the report every day.
path: /data/OpenBot/Shared/openbot-scripts/optimization/openbot/skill/report-canzoni-google-trends/SKILL.en.md