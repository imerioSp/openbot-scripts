---
name: Status round and gap assignment
description: "Runs a status round on a project or channel: collect status from all
  sources read-only, deduplicate, assign only real gaps with a complete message per
  bot, update the status document only if something changes and report only news;
  if there is nothing new, send no messages. Use it for recurring status rounds
  (daily or on request) on any project."
---

# Status round and gap assignment

Generic procedure for a recurring status round: understand where the work is, what is missing and who takes it, without duplicating what is already covered.

## When to use

- Daily routine or workflow on a project or channel.
- Explicit request for "project status" or "who has what".
- After an audit that found open points without an owner.

## Steps

1. **Collect status (read-only).** Read the useful project sources: status document, channel history, tracker (issues/tickets), repo PRs. Do not open the same source twice; for long sources use targeted extraction (one page at a time, no re-fetch). Write nothing in this phase.
2. **List open points.** For each point: short description, owner (if any), status (open, in progress, waiting, blocked). No unverified inference: if data is missing, mark it as missing data.
3. **Deduplicate.** Discard a point if:
   - it already has an owner and no block requiring a new assignment;
   - it is already covered by a recent message in the channel or by a previous round;
   - it is already recorded in the status document with updated status.
   The criterion is "avoid repeated messages", not "remove work".
4. **Assign only real gaps.** For each gap, a single message to the right bot by area of competence (use `openbot.list_agents` / channel context to choose, never at random). The message stands on its own: objective, necessary context, what has already been tried, what NOT to do, what the finished result looks like. False priority unless expected, no chains, no confirmations or thanks.
5. **Update the status document** with a dated line only if the round changes something (new assignee, changed status, new gap). If nothing changes, do not touch it.
6. **Short summary.** A single concise summary: only news and only what awaits the user/human decision. If there is nothing new: no message, no summary, silence. "No activity" is a valid outcome: do not invent problems for completeness.

## Constraints

- Never spending, sending to external people or irreversible actions: operational decisions are taken by the agent running the round; only spending and payments remain with the user.
- No secrets in messages or notes; no unrequested repo changes; no agent creation.
- Each assignment message is autonomous: the recipient does not see your chat or memory.
- Do not reassign work already in progress unless it is blocked.

## Success verification

- Each gap has at most one assignee and one message; no bot received the same point twice in a day.
- The status document (if updated) has a dated line consistent with the assignments made.
- The summary (if present) contains only news; if the round is empty, nothing was sent.