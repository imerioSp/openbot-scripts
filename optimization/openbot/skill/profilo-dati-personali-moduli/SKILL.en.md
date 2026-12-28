---
name: Personal data profile for forms
description: Fills forms with the personal data already saved in the OpenBot Vault instead of asking for it every time. Use it for sign-ups, contests, checkout, and forms that ask for name, surname, tax code, phone, address, or email.
---

# Personal data profile for forms

## Goal
Use the data already known about the user, asking only for what is truly missing.

## Procedure
1. Before writing in chat, search the Vault: `openbot_browser.list_vault_items` and pick the `contact` item that matches the person or account of the form.
2. Map the form fields onto the Vault data: name, surname, tax code, phone, email, address, postal code, city, province, country.
3. If a field is missing in the Vault, before asking for it search in the durable memories already saved (`openbot.search_memories`, for example "date of birth", "sex"): if the data is there, use it without repeating it to the user.
4. If the field is also missing there, do not invent it and do not deduce it: use `openbot_browser.request_vault_item` with `kind=contact` and the fields you know, or stop that form and report the missing field in one line.
5. Fill the form with `openbot_browser` on the open tab. Do not paste personal data in chat, in shared tables, or in shared files.
6. After filling, take a snapshot and check every field. Before submitting, show the preview and ask for confirmation, unless the user has already approved the submission or the routine provides for it.
7. If the site rejects a datum, report the exact message and do not retry random values.

## Constraints
- A Vault datum is never moved into another app or another account without need.
- Do not save passwords, OTPs, or tax codes in the skill, in memory, or in a report.
- If the Vault is not available, say so and indicate what is needed; do not ask for sensitive data in chat.

## Verification
- Every filled field comes from the Vault, from an already-saved memory, or from the user at that moment.
- No invented data.
- The submission happened only with confirmation or authorization already given.