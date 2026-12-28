---
name: "Cloudflare domain + Pages"
description: "Connect a domain to a site on Cloudflare Pages or Workers (DNS on Cloudflare, www redirect, TLS/SSL) and verify everything works. Use when a domain must be configured or migrated to Cloudflare, when TLS or redirects fail, or before declaring a site online."
---

# Cloudflare domain + Pages

## Goal
A domain that opens the site on Cloudflare, with correct DNS, a single canonical host (apex or www), HTTPS forced and strict TLS, demonstrated with real commands.

## Before touching anything
1. Ask (or derive from given data): domain, where registered (registrar), where DNS currently are, and destination site (Pages project or Worker).
2. Verify real state, not told state:
   - `dig +short NS example.com` (who manages DNS now)
   - `dig +short A example.com` and `dig +short CNAME www.example.com`
   - `curl -sI https://example.com | head -5`
3. Do not change DNS of a domain the user did not name. Do not touch MX/email records (incoming mail) without asking.
4. If a record is ambiguous or another service already exists (email, another site), ask before overwriting.

## Procedure
1. **Add site on Cloudflare**: dashboard → Add a site → domain → Free plan. Cloudflare shows two nameservers.
2. **Change nameservers at registrar** (IONOS, GoDaddy, etc.): replace current with Cloudflare's two. Propagation may take minutes to 24 hours; verify with `dig +short NS example.com` until Cloudflare's appear. From then on records are managed only on Cloudflare, not registrar.
3. **Create DNS records** in Cloudflare:
   - Pages project: `CNAME @ → <project>.pages.dev` (apex uses CNAME flattening, ok) and `CNAME www → <project>.pages.dev`, both proxied (orange cloud).
   - Worker with custom domain: add domain in Worker settings and let it create records.
   - If hosting gives fixed IPs, use `A`/`AAAA` instead of CNAME.
   - Do not duplicate: one record per host name.
4. **Choose canonical host** (apex or www) and redirect the other with a 301 Redirect Rule:
   - Rules → Redirect Rules: from `www.example.com/*` to `https://example.com/$1` (or vice versa), 301 permanent.
   - Keep the www DNS record (proxied), otherwise redirect won't start.
5. **Secure TLS** in SSL/TLS:
   - Encryption mode: **Full (strict)** (not Flexible: causes redirect loop).
   - Always Use HTTPS: **on**.
   - Minimum TLS: **1.2** (1.3 if site doesn't use old clients).
   - Automatic HTTPS Rewrites: on.
   - HSTS only if site is ready (hard to undo).
6. **Verify with evidence** before saying "online":
   - `dig +short NS example.com` → Cloudflare nameservers
   - `curl -sI http://example.com | head -3` → 301 to https
   - `curl -sI https://example.com | head -5` → 200 and Cloudflare header
   - `curl -sI https://www.example.com | head -3` → 301 to canonical host
   - `openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | openssl x509 -noout -dates -subject` → valid cert
   - Open page and check no mixed content (http images/scripts).
7. **Report**: domain, nameservers, records created, canonical host, TLS mode, command results. If something unverified, say so.

## Typical errors and cause
- **NXDOMAIN / site not found**: nameservers not propagated or missing record.
- **522 / 521**: Cloudflare reaches hosting but origin doesn't respond: check Pages project or IP.
- **525 / 526**: origin certificate invalid: Full (strict) requires valid cert on origin; use Full only if no alternative.
- **Redirect loop**: Flexible mode with origin forcing https, or redirect pointing to itself.
- **www unreachable**: missing www record or not proxied.
- **Email gone**: you overwrote MX records: restore immediately.

## Rules
- One change at a time on DNS, verified before next.
- Never credentials or tokens in chat or shared commands.
- "Done" only with verification commands executed and their outcome.
" path="/data/OpenBot/Shared/openbot-scripts/optimization/openbot/skill/dominio-cloudflare-pages/SKILL.en.md