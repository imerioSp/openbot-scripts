---
name: google-connectors-via-composio
description: "Generates Composio authorization links (connect.composio.dev/link/...) to connect Gmail, Google Drive and YouTube without using the browser, with a short expiry and activation verification; handles multiple distinct accounts per address."
---

# Google connectors via Composio

## Procedure
1. For each requested service (Gmail, Google Drive, YouTube) and for each account, generate a Composio `connect.composio.dev/link/...` link via the Composio connection tool.
   - Do not try to complete the authorization via browser: the Google page must be opened only by the user.
2. Send all the links in a single message, listed by service and by account. Indicate the expiry (within 10 minutes): an expired link must be regenerated, not reused.
3. Ask the user to authorize each link with the correct Google account and to reply "done" after each authorization.
4. After each confirmation, verify immediately with the Composio tool that the connector is active. Confirm which accounts are active before declaring it finished.
5. For each account after the first, generate new dedicated links.
   - Do not assign aliases: the connector does not accept them; accounts are distinguished by address.
   - Do not reuse links for accounts already connected (each authorization is valid for a single account).
   - Ask for confirmation of which account is active after the authorization.
6. After each verification, clean up with the Composio tool the connections left pending (unused links stay pending and confuse the state).
7. At the end, usage happens directly via the connector, without opening the browser.

## Constraints
- No secrets in chat.
- Do not declare "connected" without Composio verification.

## Verification
- Each connector is active in the Composio state.
- The user has confirmed the correct account for each connection.
- Accounts identified by address, without aliases.
- Pending connections removed.