---
name: Public contest search and registration
description: Searches for open Italian public contests with direct registration only on the organizer's site, filters them by reading the rules, and, with the user's permanent ok for registrations and confirmations, fills the form with data from the Vault and records outcome and deadlines. Use it for daily public contest search and registration (not for the public il progetto catalog).
---

# Public contest search and registration

## Procedure

1. **Retrieve user data from the contacts Vault** (name, email, phone, address, date of birth if available).
   - If a required form field is missing, stop and ask for it: a form with invented data is a wrong registration.
   - Do not save personal data in chat or in the log beyond the strict minimum.

2. **Search for open contests in Italy** with browser or web search. For each one collect: prize, requirements, deadline, direct link, and link to the rules.

3. **Filter already during the search**:
   - Include only contests with direct registration on the organizer's site.
   - Always exclude those requiring interactions on Instagram or Facebook (follow, comment, DM, Story, like): the bot cannot complete them.
   - Discard those with mandatory purchase and the suspicious ones (payment request, phishing, mandatory newsletter).

4. **Read the rules in full** before proposing a contest. Decision points:
   - If it forbids automated participation, do not register: report it only as manual participation.
   - If a purchase is required or the rules are not fully readable, discard.
   - If data or documents are needed that you do not have, stop and ask.
   - If marketing/profiling consents are optional, leave them off (NO) unless the user explicitly requests them.

5. **Send the list to the user** (5-10 contests) with prize, requirements, deadline, and link. For registrations and email confirmations proceed without waiting for another ok (user's permanent ok), except for payments, purchases, or missing data.

6. **Open the form and fill it** with the Vault data. Fill only the required fields, without inventing or deducing values.

7. **Before submitting, check the screenshot/snapshot of the filled form.** If the user has already given permanent ok for registrations or the routine expects it, send without asking for further confirmation. Stop only for payments, purchases, CAPTCHA, password, or missing data.

8. **Submit the registration.** If a CAPTCHA or anti-bot block appears, stop, send the screenshot and ask the user to complete it: do not try to bypass it.

9. **Handle double opt-in**: if a confirmation email arrives after submission, open the link from the mailbox indicated by the user and confirm without asking ok. Note if the browser is server-side and not on the user's PC.

10. **Update the log** (`concorsi-registro.md`) for every contest touched: name, link, status (proposed/filled/submitted/confirmed/discarded), outcome, deadline, consent chosen, next action.

## How the user wants the result

- Write in English, with times in the Europe/Rome time zone.
- Short and ordered list, with links and requirements highlighted; no walls of text.
- A single message per update, without repeating what has already been said.
- Do not report more contests that require social.
- Stop and ask only for payment, purchase, CAPTCHA, password, or missing data; do not open useless confirmation rounds.

## Final verification

- Every proposed contest has rules read and a direct link.
- No submission with payment/purchase; no invented data.
- The log is updated for every contest touched.
- If data is missing or there is a CAPTCHA, the chat contains a question, not a registration.