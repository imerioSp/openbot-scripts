---
name: Contest sign-ups and confirmations
description: Signs the user up for online contests and completes the email
  confirmations (double opt-in), updating the contest register. Use it when you need
  to register for a contest, confirm a sign-up via email or verify the status of an
  account, without waiting for an ok for these actions.
---

## Procedure

1. **Prepare the credentials.** Retrieve the account from the OpenBot Vault with `openbot_browser.list_logins` and enter the password with `submit_secret`: never write it in chat, because chat is not a secure channel.
2. **Read the terms before signing up.** If it forbids automated participation, stop and report it: violating it invalidates the participation.
3. **Fill in the form** in the persistent browser using only the data the user has provided (contacts from the Vault). If data is missing, stop and ask: an invented field can invalidate the sign-up.
4. **Stop in front of a CAPTCHA** or an interaction the browser cannot complete: ask the user to intervene.
5. **Send the sign-up without waiting for the ok.** The user has authorized sign-ups and email confirmations: do not stop to ask confirmation for these actions.
6. **Complete the double opt-in.** Open the confirmation link received by email. If the link has already been used, log in with the credentials from the Vault and verify the account is active, instead of reusing the link.
7. **Email already registered?** Do not force a second sign-up if the terms allow only one participation: log in and verify the existing account, considering the sign-up already done.
8. **Update the contest register** (OpenBot table or work file) for every contest touched: link, status, outcome, deadline.
9. **Close with a single message** to the user, in Italian, one line per contest.

## When to stop

Interrupt and report what is needed if these appear:
- a payment or purchase request;
- a CAPTCHA;
- a wrong password;
- missing data.

## How it wants the result

Short lines in Italian: contest name, outcome (signed up / confirmed / already signed up / skipped) and a brief reason. The register updated and consistent with what was done.

## How to verify

- The account is active or the sign-up confirmed.
- The register has one line per contest with status and deadline.
- No password or sensitive data appears in chat.
- No payment or purchase was made.
