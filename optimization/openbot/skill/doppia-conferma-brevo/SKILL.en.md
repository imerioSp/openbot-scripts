---
name: "Brevo double opt-in"
description: "Configure Brevo double opt-in (DOI) for site subscriptions: create the template with confirmation link, connect the DOI endpoint to code, set production variables and verify the flow. Use when user asks to enable double opt-in or when a subscription must be confirmed via email."
---

# Brevo double opt-in

## Procedure
1. Verify access to Brevo account. Use already-open session; if missing, ask user to log in (also with Google) and do not ask credentials in chat. Check sender domain is verified; if not, stop and report what's missing. Do not involve Configurator: this is account config, not PC.
2. Do not look for a `double opt-in` toggle in UI: it doesn't exist. Instead create a Brevo template for DOI, with clear subject/body and confirmation link exactly `{{ params.DOIurl }}`.
   - Rule: use only that placeholder for the link, otherwise contact won't truly be confirmed.
3. Note the numeric template ID and pass to app via env var `BREVO_DOI_TEMPLATE_ID`; also set `SITE_URL` with public URL of environment.
   - Rule: do not hardcode ID or URL in code, because they change per environment and update without code deploy.
4. In subscription code, call official Brevo DOI endpoint (API v3, `POST /v3/contacts/doubleOptinConfirmation`) passing email, `templateId`, destination list and redirect URL. Read API key from env secret.
   - Rule: never commit API key nor log it.
   - Rule: if `templateId` or URL missing, endpoint errors; validate params before call.
5. Keep previous behavior when `BREVO_DOI_TEMPLATE_ID` not configured: subscribe as before and log a warning.
   - Rule: fallback avoids breaking not-yet-configured environments.
6. Add tests with mocked Brevo: verify DOI endpoint called with correct template, link uses `{{ params.DOIurl }}`, fallback works. Run tests, lint, typecheck.
   - Rule: no real emails in tests.
7. Commit to dedicated branch and open PR. No merge or deploy without explicit user approval.
8. After authorized merge and deploy, set in Cloudflare Pages project variables `BREVO_DOI_TEMPLATE_ID` and `SITE_URL` (hidden values) and redeploy.
   - Rule: without redeploy old values remain, even right after adding variables.
   - Rule: check values before saving and do not show them in chat or logs.
9. Verify domain responds 200 and `www` redirects (301) to public URL.
   - Rule: if either check fails, stop and report, because DOI is unreachable.
10. After domain verification, try a real subscription with a test address provided by user: verify email receipt, link opening and passage to confirmed contact in Brevo list.
    - Rule: without deploy DOI stays inactive, so do not declare active before this test.
    - Rule: if user provides no test address, declare the test was not done instead of marking DOI active.

## Expected result
Reply in Italian, concise. Indicate: what created in Brevo, required env vars, files and PR touched, checks performed and what awaits user (merge, deploy, test). Use `Serve da te:` only if there is a real user action. Avoid useless details and don't repeat what other bots already said.

## Final check
Before closing verify: template with `{{ params.DOIurl }}`; ID in `BREVO_DOI_TEMPLATE_ID`; correct `SITE_URL`; DOI call with API key from secret; fallback present; tests green; no unauthorized merge or deploy; variables set in Pages project and redeploy done; domain 200 and `www` redirect; subscription test performed or declared missing.
" path="/data/OpenBot/Shared/openbot-scripts/optimization/openbot/skill/doppia-conferma-brevo/SKILL.en.md