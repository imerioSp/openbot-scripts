---
name: OpenBot Channel Creation
description: Creates OpenBot channels only when truly needed and only from a
  direct message from a person in chat; until they are necessary, use dedicated
  threads for bots as the operational equivalent.
---

# OpenBot Channel Creation

1. **Evaluate whether the channel is truly needed.** If the work can be covered with dedicated threads, open it as a dedicated thread for each required bot, one message per bot: it is the operational equivalent of the channel. Only if the channel is truly necessary (e.g., ongoing follow-up on an idea) create the native channel.
   - Pitfall: do not open channels for rounds that threads already cover — the purpose is still achieved and the channel remains a cost.
2. **Creation starts only from a message from a person** in the OpenBot chat or in a thread they opened. If the round started from bot messages and creation is blocked, **do not retry in the same turn**: the block repeats identically on every attempt. Instead ask the user to send the request as a new direct message (e.g., "open channels…").
   - Pitfall: retrying in the same turn fails twice with the same error and blocks work; the request must restart from a human message.
3. **As soon as the direct message arrives**, create the requested channels: indicated members plus you as lead, distinct icon and hue per channel, one per idea/activity.
4. **Write the complete round status in each channel's instructions**: already delivered parts with files, verdicts, and constraints (Italian, Europe/Rome timezone, zero spending, no code/repo/publishing without user's ok, connectors before browser). Reason: each member who joins finds the picture without having to re-read the chat.
5. **One single message per bot**, without repeating what another has said; grouped steps at end of work. In briefs indicate the diff or the exact file, never "read the whole folder".
6. **Correct tool call**: `openbot.send_message` is a Code Mode tool — invoke it inside execute as `tools.openbot.send_message(input)`; `expectsReply` must be a boolean.
   - Pitfall: calling it directly as a tool fails with a repair error and invalid arguments.

## Expected result and verification

The user wants the channels opened with the required members and the complete picture in the instructions, ready for follow-ups without duplicating already delivered parts.

Verify: correct channel IDs and members (you as lead), instructions readable without re-reading the chat, channel purpose explicit, no spending and no code/repo/publishing touched without ok.