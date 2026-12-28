---
name: check-performance-affidabilita
description: Checklist for verifying performance and reliability of a web app (Core Web Vitals, resource budget, edge cases). Use it when you need to evaluate or define speed and robustness requirements.
---

# Performance and reliability check

## Goal
Give a clear verdict: what is ok, what is not, what to measure, with thresholds.

## Procedure
1. **Performance budget**: total JS/CSS, images/fonts, requests; Core Web Vitals targets (LCP, INP, CLS) on mobile.
2. **Loading**: render-blocking, code-split, lazy load, cache/static assets.
3. **Runtime**: work on the main thread, heavy calculations, obvious memory leaks.
4. **Reliability**: edge cases (offline, timeout, API error, empty/invalid input, unsupported browser), retry/idempotency where needed, gradual degradation.
5. **Measure**: how to verify and pass/fail threshold. MCP connectors first if assigned (lighthouse for audit and score, chrome-devtools for trace, network and console, k6 for load); otherwise the CLI:
   - Lighthouse: `CHROME_PATH=/data/OpenBot/Shared/ms-playwright/chromium-1255/chrome-linux64/chrome lighthouse <url> --chrome-flags="--headless=new --no-sandbox" --only-categories=performance,best-practices --form-factor=mobile --output=json --output-path=/tmp/opencode/lighthouse.json`.
   - k6 for a light load: script with ramp 0→10 users in 30 s and explicit thresholds (e.g. `http_req_duration: ['p(95)<500']`, `http_req_failed: ['rate<0.01']`); report p95, error rate and requests/s.
   Repeat the measure before and after a change with the same profile. If a tool doesn't run, say so: no invented numbers.

## Output
Table: `area | check | state (ok/ko/to measure) | evidence | fix`.

## Verification
- Every "ok/ko" has evidence or a command/measure.
- Thresholds are numeric and realistic.