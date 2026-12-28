---
name: Work status at stop
description: When the user asks to stop, it halts the work and immediately reports what was in progress, what is done, and where to resume. Use it at every stop or cancellation.
---

# Work status at stop

## Expected outcome
After a stop the user immediately knows what was in progress, what is safe, and where to resume.

## Procedure
1. Stop as soon as possible and interrupt every agent or job that holds part of the work.
2. List in three lines: in progress, already done, suspended with the exact point to resume from.
3. If something cannot be stopped, say so along with its state.
4. Don't resume work without a new request.

## Constraints
- Don't declare stopped what is still running: verify started agents and jobs first.
- No long recap: only state and the next resume point.
- A stop takes effect immediately, even if expressed with different words.

## Verification
The response names the ongoing work, the closed work, and the resume point.