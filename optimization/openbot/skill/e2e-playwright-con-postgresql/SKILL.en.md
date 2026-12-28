---
name: E2E Playwright with PostgreSQL
description: Run end-to-end Playwright on an app requiring PostgreSQL and an admin session, using shared pgtest cluster and a dedicated database with only fake data. Use when E2E fail or don't start due to missing database or admin login, or when verifying a PR touching authenticated flows.
---

# Procedure

## 1. Prepare environment
- Check project commands (package.json, Makefile, CI) and use expected ones for unit, lint, typecheck, build.
- Read `/data/tools/pgtest/README.md` before touching cluster.
- Use local preview (`astro preview`, `next dev/start` on local build, `vercel preview`) or Vercel preview deployment.
- Rule: never open production domains; if no preview, report and skip browser test.

## 2. Start shared cluster
- `pgtest status`.
- If off: `pgtest start`.
- Note initial state: needed for final cleanup.
- Connection: `postgresql://postgres:<password>@127.0.0.1:5433/<db>`.
- Rule: do not reuse other agents' database, tests contaminate each other; create dedicated database.

## 3. Create dedicated database
- `createdb -h 127.0.0.1 -p 5433 -U postgres <project>_te_<context>`
- Populate with seed or fixture of fake data only.
- Rule: no production, personal or real credential data, because database is shared and temporary.

## 4. Configure admin session
- Generate bcrypt hash for test admin password and insert into seed or database.
- Verify app connection to database before investigating login.
- Rule: if admin login fails, first check correct database and valid bcrypt hash, because session isn't missing when these are right; do not bypass app auth.

## 5. Start app locally
- Point app to dedicated database via env var (e.g. `DATABASE_URL`).
- Wait for port or healthcheck to respond before launching Playwright.
- Rule: do not change production logic except minimum to make code testable.

## 6. Run E2E
- Smoke: `npx playwright test <spec-smoke> --project=chromium`.
- Targeted spec: `npx playwright test <spec> --project=chromium`.
- To exclude flaky: `npx playwright test <spec> --repeat-each=3`.
- Save logs in temp folder (`--reporter=list` or file output).
- For 401 flows verify: re-login dialog, draft and selection preserved, real re-login.
- Rule: use Chromium as in CI, other engines may not be installed in job.
- For iPhone tests with WebKit use wrapper setting Xvfb and `headless: false`, because without display browser won't start.

## 7. Cleanup
- Stop app.
- `dropdb -h 127.0.0.1 -p 5433 -U postgres <project>_te_<context>`
- `pgtest stop` only if cluster was off before run; otherwise leave running.
- Rule: do not stop an already active cluster, because it interrupts other agents' work.

# Result
- Report per ticket or project: PASS/FAIL, command run, test count, essential evidence and logs.
- If a test is red, report failed command and essential output, without silently moving on.
- No merge, deploy, PR or issue without explicit ok.
- If nothing to report, use `routine_no_update`.

# Verification
- Targeted spec passes 3 times out of 3 without flaky.
- Dedicated database dropped and cluster in initial state.
- Report cites log/PR links and green test count.
