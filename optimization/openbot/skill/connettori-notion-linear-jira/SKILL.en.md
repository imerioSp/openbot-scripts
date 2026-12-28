---
name: notion-linear-jira-connectors
description: "Use the Composio connectors to read and write on Notion, Linear and Jira when the direct MCP connectors are not exposed or return an error, avoiding getting stuck and respecting the formats required by Linear."
---

# Notion, Linear, Jira connectors

## Procedure
1. Check the direct MCP connectors (Notion, Linear, Jira). If they are not exposed or return an error, switch to the Composio connectors to read and write (do not get stuck).
2. Before creating Notion pages or Linear issues, check the exact names of the fields required by the tool schema. Do not use `title` for `notion_create_pages` (unknown field).
3. Linear: use only labels that already exist. Retrieve the team's available labels first and reuse them; `addLabels` fails if one does not exist.
4. Linear: pass `teamId` as a UUID (a short identifier/name is not accepted).
5. Linear: for colors use only hexadecimal values.
6. If an MCP tool is not available in the session, save the deliverables in `Shared` as a ready draft and import/publish via Composio, without waiting.
7. When you notify other bots: a single message per bot, Composio rule, `priority false`, no request for a reply.

## Error handling
- Validation error (`unknown field`, `teamId must be a UUID`, `color must be a hexadecimal color`, label not found): fix the field and retry once; if it persists, report the exact error and the payload used.
- Never invent IDs/slugs/topics: re-read them from the schema or from the previous result.

## Verification
- No validation errors on the fields above.
- Pages/issues created or updated and link or ID noted in the deliverable.
- A single message sent per bot (if necessary).