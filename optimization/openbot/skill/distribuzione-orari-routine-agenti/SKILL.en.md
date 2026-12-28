---
name: "Agent routine schedule distribution"
description: "Redistributes agent routine schedules to avoid conflicts, ensuring at least 15 minutes between starts. Use when the user asks to fix, check or reschedule routine times."
---

# Agent routine schedule distribution

## Procedure

1. **Collect all routines of all agents**: for each read name, agent, status (active or paused), schedule expression and timezone. Use harness routine tools for read and edit; if data missing, ask instead of assuming.
2. **Normalize times into one timezone** (Europe/Rome) before comparing. Rule: convert routines declared in UTC, otherwise you create false conflicts or miss real ones.
3. **Simulate the next 60 days** computing every start time. Rule: respect each routine's real anchor (weekly, weekday, monthly, every N days), because assuming only weekly recurrence falsifies monthly routines.
4. **Order starts in time and find conflicts**: pairs starting less than 15 minutes apart. Rule: threshold is between start times; if user means distance between end of one routine and start of another, ask first.
5. **Move only conflicting routines**: choose the free slot closest to original time and keep frequency, day and time band (morning, afternoon, evening, night). Rule: do not rewrite routines already at least 15 minutes apart, because unnecessary change increases risk of new conflicts.
6. **Leave paused routines unchanged.** Rule: a paused routine occupies no slot, but should not be moved without request.
7. **Apply one move at a time and re-simulate after each change.** Rule: moving a routine can create a new conflict, so verification must run on the whole updated set.
8. **Re-verify 60 days** after last change: minimum distance at least 15 minutes and zero conflicts.
9. **Report in a single chat message**, only changed routines (agent, routine, from → to), count of unchanged and paused, and busiest day with max starts.

## Decisions
- If user also asks periodic check, create a control routine every 30 days in a free slot, same procedure. Rule: do not create control routine unless explicitly asked.
- If no free slot in original time band, propose nearest slot and wait for confirmation before applying.
- An explicit user order counts as confirmation; for non-requested changes ask first.

## How user wants result
- Italian, concise, single answer: table of only changes in format `Agent | Routine | From → To`.
- No list of already-ok routines and no process details.

## How to verify
- Re-simulate: minimum distance ≥ 15 minutes and no pair under threshold.
- Compare before/after: for each moved routine frequency, day and time band unchanged.
- Paused routines identical to before; active routine count unchanged.
- No time interpreted in wrong timezone.
- If periodic control routine created, it is active and in a free slot.
" path="/data/OpenBot/Shared/openbot-scripts/optimization/openbot/skill/distribuzione-orari-routine-agenti/SKILL.en.md