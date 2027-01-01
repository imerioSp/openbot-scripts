---
name: Low-consumption Notion access
description: "Procedure to find and read Notion pages with MCP tools (notion-search, notion-fetch), reducing token consumption: one page at a time, targeted extraction, no re-fetch, and saving huge output to a local file."
example-prompt: Read the Notion page 'il progetto (Kurodoko) — Detailed analysis and business case' using only MCP tools, without using the browser.
---

# Low-consumption Notion access

## Purpose
Retrieve the content of a Notion page (URL, title, content) with Notion MCP tools, without wasting tokens: the page is read at most once per turn, only the needed sections are extracted, and huge output is saved to a local file instead of being re-read.

## Procedure
1. Check the connection: in execute, `search({query:"notion"})` to list the `tools.notion[...]` tools. If missing, use the Composio connectors (see skill "Notion Linear Jira connectors").
2. Find the page: `tools.notion["notion-search"]({query:"..."})` with title or keywords. You get a URL or ID. Do not use webfetch on `app.notion.com` URLs: those pages are private and not reachable by webfetch.
3. Read the page: `tools.notion["notion-fetch"]({id: <url or id>})`. Check the omission flags (`truncated`, `unknown_block_count`, `unknown_block_ids`) and the consistency between URL and title.
4. Reduce tokens:
   - One page at a time: do not re-fetch the same page in the same turn.
   - From the "text" response (Notion-flavored Markdown) extract only the requested sections; do not re-read the entire output.
   - If the page is huge and the result is truncated, save the whole output to a local file (shell/python) and work on the file.
5. Update: `tools.notion["notion-update-page"]` with the page ID, after verifying the fields from the fetch.

## Constraints
- The content is Notion-flavored Markdown: do not interpret or rewrite it with invented standard Markdown syntax.
- Do not invent IDs, properties or values: re-read from the schema or the result.
- Every extracted datum must be citable to its source (Notion page or verified URL).

## Verification
- The found page has a URL/ID consistent with the search.
- The truncation flags are checked.
- The extracted content comes from a single fetch of the page.