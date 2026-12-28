---
name: Composio link expiring
description: "Handles expired or lost Composio connection links: reuses the existing connection, generates a new one if needed and verifies it. Use it when a connect.composio.dev link no longer works or an account is not shown as connected."
---

# Composio link expiring

## Outcome

The account is connected and verified, or you know exactly what is missing. The links are single-use and expire in a few minutes: you do not keep them nor resend identical ones.

## Procedure

1. Before generating anything, check whether the connection already exists: `COMPOSIO_SEARCH_TOOLS` on the action to perform and verification of the active account.
2. If the connection exists, use it. An expired link does not mean the account is disconnected.
3. If it is truly missing, call `COMPOSIO_MANAGE_CONNECTIONS` for the right toolkit and get a new link.
4. Deliver a single link at a time, saying which account it is for and that it expires in a few minutes.
5. When the user says "done", verify that the connection is active with a minimal real call.
6. If the link expires again, generate another one without repeating the same failed action.
7. With multiple accounts of the same service, distinguish by address and connect only the one the task names.

## Constraints

- Do not ask for or report keys or passwords in chat.
- Do not use Composio for GitHub when the GitHub MCP server exists, except for the PR Approver exception.
- Do not declare an account connected without a successful verification call.

## Verification

A real call to the tool with that account responds without an authentication error.
