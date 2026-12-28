---
name: backend-api-conventions
description: Conventions for backend development (API, DB, errors, security,
  migrations). Use it when you write or modify backend endpoints, data models,
  or jobs.
---

# Backend/API conventions

## Goal
Predictable, secure, easy-to-change backend code.

## Procedure
1. **Contract**: validated input (schema), typed output, consistent errors (code/message).
2. **Data**: reversible migrations, safe queries (parameterized), transactions where needed.
3. **Security**: authn/authz on every sensitive endpoint, no secrets in code/logs, rate limiting where needed.
   - For external URL allowlists do not rely on `urlparse` alone: reject backslashes, userinfo, and non-standard ports, compare the canonical netloc and normalize the URL before use, because requests/urllib3 may connect to a different host than the one `urlparse` reports.
   - For webhook secrets deny by default if they are missing; allow opt-out only in explicit local development, never in production or on Vercel previews.
4. **Reliability**: idempotency for repeatable operations, sensible timeouts/retries, useful logs.
5. **Tests**: happy path + edge/error cases.

## Output
- Notes on contract, migrations, risks, added tests.

## Verification
- Input validation present.
- No hardcoded secrets; errors do not expose internal details.
- URL allowlist covered by tests with external host, redirects, and URLs with userinfo or backslashes.
- Webhook without secret rejected even outside production.