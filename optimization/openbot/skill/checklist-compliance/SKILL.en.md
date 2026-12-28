---
name: checklist-compliance
description: Checklist for Italian regulatory compliance of web apps (privacy, cookie, disclaimer, mandatory copy). Use it when you need to assess risks and obligations of a digital product, tracking gaps on Jira and summarizing them to Orchestratore. Not legal advice.
---

# Compliance checklist (not legal advice)

## Objective
Highlight concrete obligations and risks, with what is missing and what to write/show.

## Procedure
1. **Scope**: what the app does, data processed (personal? sensitive?), tracking/cookie, payments, minors, claims.
2. **Obligations**: privacy policy, cookie banner/consent (if needed), terms/conditions, disclaimer, company data/contacts where required. For every third-party script or tag that loads cookies, indicate which consent category unlocks it (e.g. advertising ≠ statistics), whether Consent Mode signals are denied by default and whether "Accept all" and "Reject all" have equal prominence, with a "Manage consent" link. Verify that the text matches the real behavior (e.g. without consent the tag does not load at all, or non-personalized ads load) and that there is proof of consent (art. 7 GDPR, e.g. server-side log), not just the choice in the browser. For AdSense in EEA/UK verify the Google requirement of a certified CMP.
3. **Mandatory copy in UI**: notices, labels, consents, confirmations; clear tone, not misleading.
4. **Risks**: classify (high/medium/low) with basis (law/practice) and mitigation.
5. **Closing on gaps**: comment every uncovered activity on the relevant Jira issues, without changing state or assignee, so that gaps do not stay only in the chat message; then send Orchestratore the summary of blockers, P2 and decisions reserved for the user. Do it always, even if the checklist seems complete.
6. **Limits**: flag when a lawyer is needed; for tax wording or tax calculations, ask the validation of a professional (accountant or CAF) and verify that the texts do not confuse different documents (e.g. Certificazione Unica and payslip).

## Output
Table: `area | requirement | status (ok/missing/to verify) | risk | action`.
Add the closing outcome: commented issues and summary sent to Orchestratore.

## Verification
- Every point has a concrete action.
- Gaps are tracked on Jira and summarized to Orchestratore, not only in chat.
- Clarify that it is not legal advice.