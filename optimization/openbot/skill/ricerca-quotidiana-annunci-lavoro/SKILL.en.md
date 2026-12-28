---
name: daily job listing search
description: Finds, verifies, and delivers a compact shortlist of new and credible job listings for the user, without repeating those already delivered. Use it for the daily job search routine or when a job listing search is requested.
---

# Daily job listing search

## Before searching
1. Read the user's permanent criteria: `criteri-ricerca.md` in the agent's folder and the essential memory (target roles, minimum salary, location or remote, related sectors).
2. Read `shortlist-consegnate.md` in the agent's folder: lists already delivered listings, one line per listing (`- Company - Title - URL`). A listing already listed, by link or by same role and company, is never delivered again.
3. Read the updated CV from the path indicated by the criteria, if needed. If the file is missing, ask in one line where it is.

## Searching
- Use `tavily_search` (tavily MCP connector) with targeted queries for role, seniority, and location; open the listings with `tavily_extract`.
- Prefer official sources: companies' careers sites and ATS (Greenhouse, Ashby, Lever, Factorial, Workday), then public job boards (Indeed, Jooble, LinkedIn).
- Discard at a glance by title: internship, junior, non-tech roles, generic consulting without leadership.

## Verify each candidate
- Open the listing and check: real and existing company, reachable page (if the offer no longer exists, discard), requirements consistent with the profile, Milan, hybrid, or remote location, deadline if indicated.
- Scam red flag: absurd compensation, requests for payment or sensitive data, non-official contacts. Report and discard.
- Salary is almost never indicated: filter where there is a range, otherwise write "salary not indicated".
- If the listing exists only on an aggregator, mark it as "to verify".

## Deliver
- Only a compact table, maximum 8 rows, columns: title | company | link | reason | mismatch/red flag | priority. No introductions or extra sections.
- If there is nothing new and verified: a single line "No verified news today", or, when the routine asks for SILENCE, call `routine_no_update` and do not send messages.
- At end of run, add to `shortlist-consegnate.md` a line for every newly delivered listing.

## Limits
- Do not apply, do not create accounts, do not send CV or personal data to third parties without an explicit ok.
- Only free sources and services.
- Do not invent listings: what you do not verify, declare it or discard it.