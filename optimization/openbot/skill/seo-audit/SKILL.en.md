---
name: seo-audit
description: "Automated SEO audit of a website: HTTP, robots, sitemap, meta tags, canonical, hreflang, JSON-LD, performance and status on Google Search Console and Bing. Use it when you need to verify or improve a website's indexing."
---

# Automated SEO audit

## Objective
A prioritized report: what blocks indexing or organic growth, with a concrete fix and estimated impact. No raw checklist: every item is executed and verified.

## Procedure
1. **Scope**: base URL, languages, target (engine, country, main keywords). If missing, ask once.
2. **HTTP**: status codes (200 on main pages, real 404 for missing ones, no soft 404), a single redirect to https and the canonical domain, gzip/brotli compression.
3. **Indexing**: `robots.txt` (bots allowed, `Sitemap:` line), a valid and complete `sitemap.xml` (lastmod, consistent hreflang), self-referencing canonical for every URL, reciprocal and balanced hreflang with `x-default`, meta robots, sitemap submitted to Google Search Console and Bing.
4. **Meta and content**: distinct title and description at the right length (≈55/155 characters), a single H1, images with alt text, text present even without JS.
5. **Structured data**: parseable JSON-LD (`json.loads`) and relevant (WebSite, Organization/Person, site content); add `inLanguage` and contacts if missing.
6. **Social**: Open Graph and Twitter Card with canonical URL and image.
7. **Performance**: `lighthouse <url> --chrome-flags="--headless" --output json --output-path=/tmp/opencode/lh.json` (or `geo audit --url <url>`); read the individual audits, not just the score.
8. **Search Console and Bing**: with the `GOOGLE_SEARCH_CONSOLE_*` and `BING_WEBMASTER_TOOLS_*` connectors, verify property, registered sitemap and status of main URLs (e.g. "Crawled – currently not indexed"). Submit missing sitemaps and URLs; never claim indexing without a connector result.
9. **Keywords and content**: for strategy use `gtfa` (`--geo IT --json`, batch for multiple terms); build the editorial plan on real demand.
10. **Multilingual**: for each language title/description/H1 in the right language, correct `html lang`, canonical and hreflang consistent with the URL actually served.

## Output
- Table: `area | check | result | impact | fix | priority` (priority: blocking/high/medium/low).
- Max 10 rows, worst first. If a check cannot be executed, say so instead of inventing.

## Verification
- Every row has a result measured with a command or tool, not deduced.
- No claim about indexing, ranking or traffic without confirmation from Search Console, Bing or gtfa.
- Proposed fixes are unambiguous for FrontendBot/BackendBot to apply.
