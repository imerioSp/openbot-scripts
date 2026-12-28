---
name: Frontend test hardening
description: "Hardens frontend tests in jsdom: selectors by role and accessible
  label, fake timers for countdowns and time-based tests, hrefs independent of
  time zone and locale, DOM and init recreated per test, assertions on real state
  (aria-busy, aria-invalid, focus). Use it when writing or fixing fragile or
  flaky jsdom UI tests."
---

# Frontend test hardening (jsdom)

## Procedure

1. **Inspect the existing suite.** Open the test file and classify each test by fragility type: CSS selectors, time dependency, time zone/locale dependency, shared state, class assertions. Decide for each whether to rewrite it.

2. **Replace fragile selectors.** Prefer `getByRole` with the accessible name, then `getByLabelText` for fields, `getByText` for content; add `data-testid` only when no stable accessible name exists.
   - Rule: do not use classes or `nth-child`, they break on every markup refactor.

3. **Isolate time.** In `beforeEach`: `vi.useFakeTimers()`. For countdowns and deadlines: `vi.advanceTimersByTime(ms)` and assert the expected value. In `afterEach`: `vi.useRealTimers()`.
   - Rule: without restoring in `afterEach` later tests stay pending or fail randomly.

4. **Make hrefs machine-independent.** Build the expected value with literal strings and assert the link parameters one by one (date, title, location with fixed values).
   - Rule: do not generate the expected value with `new Date()` or `toLocaleDateString()`, the result changes with time zone and locale.

5. **Recreate DOM and init for each test.** In `beforeEach`: reset `document.body.innerHTML`, reinitialize the module with its listeners, restore mocks (`vi.clearAllMocks()` / `vi.restoreAllMocks()`).
   - Rule: without resetting listeners and init state they accumulate and tests become flaky.

6. **Assert real state, not classes.** Verify `aria-busy`, `aria-invalid`, `disabled`, and where focus goes (`document.activeElement` on the first invalid field or on the summary). For double submit: simulate two submits and check that the guard blocks the second (a single call to the handler or fetch).
   - Rule: CSS classes do not reflect the actual accessible state.

7. **Align comments with behavior.** If a comment in a production file (e.g. `js/calendar.js`) describes before/during init, verify what the code actually does and correct only the comment if it is wrong.
   - Rule: do not change production logic to make a test pass, except the minimum needed to make it testable.

8. **Run the checks.** `npm test`, then the project validators (`validate-html`, `validate-ics` or equivalents). Repeat the suite with different time zones, e.g. `TZ=UTC npm test` and `TZ=Europe/Rome npm test`.
   - Rule: consider it done only if it passes with all tested time zones.

9. **Clean close.** Stop previews and launched processes; if you started loops or servers, save PIDs in an array (`pids+=($!)`) and kill them, then verify with `pgrep -af "..."` that nothing remains. Do not merge or deploy.

## Desired result for the user

- Green, non-flaky tests, independent of machine, time zone and locale.
- Minimal production changes, only for testability.
- A single final message with: new changes, new commit SHA, test outcome (and validators).
- No merge, no deploy, no issue opened without explicit consent.

## How to verify

- `npm test` green, with the test count reported.
- Project validators green.
- Same suite green with at least two different `TZ`.
- `git log -1` shows the commit SHA on the right branch.
- `pgrep` finds no orphan processes.