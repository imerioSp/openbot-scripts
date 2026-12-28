---
name: Routine Token Cost
description: "Decides where to run an agent's routines to reduce token
  cost: [redacted] main chat, thread, and dedicated agent, considering send
  permissions and thread cleanup. Use it when a routine runs on a chat that is
  now long or when someone asks whether it's worth creating a dedicated agent."
---

# Routine Token Cost

## Procedure
1. Gather facts before advising: for each routine note frequency, what it must do (send messages to other agents, read profiles, read transcripts), and where it runs (main chat, thread, dedicated agent).
2. Estimate cost per run as the starting context size: a routine on the main chat starts from the whole chat, so it costs more as the chat grows even if the routine does little. A weekly routine on a long chat can cost more than a daily one on a short thread.
3. Before proposing a new agent, evaluate `runIn: "thread"`: moves the routine to its own thread. Rule: prefer the thread when routines only need to run and send messages, because a new agent requires profile, model, MCP, and permissions to configure and maintain.
4. Verify permissions: if the routine must send messages to other agents, the thread must have send permissions; without them, the routine runs but delivers nothing. Check before saying the thread is enough.
5. Plan cleanup: a reused thread grows with each run and starts costing like the main chat again. Rule: schedule rotation or periodic thread cleanup, otherwise the savings vanish.
6. Reduce frequency and routine work first (cadence, instructions), then move: fewer runs and shorter contexts add up. Do not propose a dedicated agent just for frequency.
7. If the deciding data is missing (how long the chat really is, how many tokens per run), ask for that data instead of guessing.

## Result
- A single clear recommendation (thread, dedicated agent, or keep it where it is) with the reason in 3-5 lines.
- Caveats that change the choice: send permissions, thread cleanup, model quota.
- The missing data point, if the choice depends on an unknown value.
- Write concisely, without repeating context the user has already given.

## Verification
- After the move, compare the starting context per run before and after (thread size vs main chat).
- Check that routines still have send permissions and that the thread does not grow without cleanup.