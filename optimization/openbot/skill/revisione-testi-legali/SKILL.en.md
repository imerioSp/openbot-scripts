---
name: legal-text-review
description: Re-reads legal drafts and pages (privacy, cookie, terms, contacts, disclaimer) of a website or digital product, lists issues by severity, proposes ready-to-paste corrected text, and separates what must be confirmed by the data controller or a lawyer.
---

# Legal text review (not legal advice)

## Goal
Give a concrete review of a legal text: what is missing, what is risky or inconsistent, what to rewrite.

## Procedure
1. **Scope**: read the indicated text or files and reconstruct what the product does (data collected, cookie/analytics, payments, minors, accounts, uploads of third-party content). When code or config is available, compare the text with the actual behavior (tags, scripts, banners, storage, actual cookies).
2. **Compare with known facts**: controller, address, VAT number, domain, contacts, provider, dates. Never invent this data: if missing, write `[TO CONFIRM]`.
3. **Check per document**:
   - privacy: legal basis, purposes, retention, recipients/extra-EEA transfers, rights, contacts, consent proof (art. 7 GDPR, e.g. server log and not only browser choice).
   - cookie/consent: real categories, consent before scripts, rejection as easy as acceptance, "Manage consent" link, signals (e.g. Consent Mode) denied by default, text-code coherence (without consent does the tag load or not?).
   - terms: minimum age, acceptable use, user content, liability, withdrawal if consumer.
   - disclaimer: service limits (e.g. result not guaranteed).
   - contacts/company data where required.
4. **Legal sources**: for a rule or a ruling use gov-it-legal-mcp (Normattiva, TAR/CdS) and cite article and link; remember the MCP text is not official and must be verified on the Official Gazette or GA portal.
5. **Classify** every issue as **blocking**, **high**, **medium**, **low**, with the why in one line.
6. **Correction**: for each point write the suggested text ready to paste.
7. **Closing**: list `to confirm with controller/lawyer` and, if requested, comment the gaps on Jira issues without changing their status or assignee.

## Quick checks that avoid frequent errors
- The text says the same thing as the code (script loading, retention duration, consent options).
- Correct law names (e.g. ePrivacy directive, not "eIDeA"); consistent dates and verb tenses; no duplicates.
- For AdSense/ads in EEA/UK: verify the Google requirement of a certified CMP when using your own banner.
- No personal or secret data in example texts.

## Output
1. Summary in 2-3 lines with the number of blockers.
2. List by severity: `[severity] issue → suggested correction`.
3. Ready-to-paste texts.
4. To confirm.

## Verification
- No invented data; every placeholder is marked.
- Every issue has at least a drafted correction.
- It is clear that this is not legal advice and when a lawyer or accountant is needed.