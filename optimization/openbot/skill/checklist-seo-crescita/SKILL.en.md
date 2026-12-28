---
name: seo-growth-checklist
description: Technical SEO checklist and organic growth plan for web apps,
  including keyword research with gtfa and the audit with the shared seo-audit
  tool. Use it when you need to define or verify indexing, keywords, content,
  and SEO measurement.
---

# SEO checklist and organic growth

## Goal
Point out priority SEO actions that bring qualified traffic, without promising rankings.

## Procedure
1. **Technical/indexing**: check robots.txt, sitemap.xml, canonical, meta title/description, headings, clean URLs, Open Graph, structured data, status codes, noindex where needed.
   - For SEO audits, use the shared tool `/data/OpenBot/Shared/seo-audit/tools/seo-audit.mjs` first (Node 18+, zero dependencies): `node seo-audit.mjs --url https://site --max 80 --md report.md --json report.json`.
   - In CI add `--fail-on P1|P2` to make the job fail on issues that count; use `--insecure` only on self-signed staging because it disables TLS verification.
   - Interpret the report by severity: P1 blocks crawl/indexing, P2 page badly represented, P3 hygiene; SEO and GEO scores are separate and Core Web Vitals are excluded because they come from CrUX data.
   - Do not modify the script in Shared: improvements are proposed to the user, because it is a shared and stable tool.
2. **Keywords and intent**: map long-tail keywords by intent (informational/transactional), one page = one main intent. For keyword research use `gtfa` with `--geo IT` (or the target market) and `--json`, saving date and window: `compare` to choose among long-tail variants of similar scale, `snapshot` to discover related and rising queries; then cross the results with the SERP via Tavily.
   - Treat the numbers as relative 0-100 indices, not as traffic volumes.
   - Check `status` and `warnings`: low-sample gaps are not zeros.
   - Do not compare different snapshots without `--calibrate`.
3. **Content**: useful title, clear answer at the top, scannable structure, internal links.
4. **Performance/mobile**: CWV and mobile usability (SEO impact), integrated with CrUX data because the audit tool does not measure them.
5. **Measure**: Search Console/analytics, queries/pages to monitor, cadence.
6. **Rotation across multiple projects**: when the work covers multiple projects, work on one at a time and save the review right away in `/data/OpenBot/Shared/giro-test-settimanale/<project>-seo-review.md` before moving to the next one: long turns get interrupted and without a partial save all the work is lost. If the turn risks being interrupted, update the partial file and report the state reached so you can restart from there.

## Output
- Priority list: `action | impact | effort | evidence/file`.
- Minimal editorial plan (max 5 pieces of content) with target keyword and intent.
- If you did an audit, report the path of `report.md`/`report.json`, the P1/P2 with the rule cited, and a summary of the fixes.
- Track the issues that surfaced: before opening an issue check whether one already exists; if Linear's free issue limit is reached, say so and track it on Jira (MYP project) or Notion.

## Verification
- No ranking promises; verifiable actions.
- Keywords with explicit intent and, if you use `gtfa`, relative indices instead of volumes.
- Audit re-checked after the fixes, with `--fail-on P1|P2` if it is in CI.
- In a rotation across multiple projects, each project has its own saved review and the issues are tracked only once, in the available tracker.