---
name: Triage agent blocked by model
description: Diagnoses an agent that isn't making progress (stalled turn, repeated steps, "model unavailable", exhausted free pool) and decides whether to retry, change model or provider, or split the work. Use it when a turn stalls or repeats, or when a provider's free quota is exhausted.
---

# Triage agent blocked by model

Goal: understand in a few minutes why an agent isn't making progress and unblock it without losing work.

## Signals and probable cause

| Signal | Probable cause | First action |
|---|---|---|
| "The agent stopped", turn without text | slow or unstable model | open `list_agents`, read the model, try a minimal task |
| "Model unavailable" | provider, key, or connector | check provider and key; it's not the model |
| Free model limit reached | pool quota exhausted | wait for the reset or switch to a free from another provider |
| Repeated steps, same tool in a loop | context too large or ambiguous instruction | split the work, new smaller context |
| Turns interrupted always on the same model | model unsuited for long tasks | use that model only for short, isolated tasks |
| 200 response but empty content | reasoning model consumed the tokens on thinking | retry with a larger output budget; if it persists, change model |
| "Internal service failure" on `opencode-go/*` | temporary instability of the Go catalog (same key as `opencode`) | try the `opencode/...` equivalent or another free provider; don't change the key |
| Turn failed with "could not save this turn" or "database is locked" | write concurrency on the SQLite database, not the model | follow the "Mitigare lock SQLite OpenCode" skill; don't resend the same request |

## Procedure

1. Read the real state with `openbot.read_agent` or `list_agents`: provider, model, fallback, limits.
2. Run a minimal test with the configured key (if you have the "Test live provider and model" skill, follow it). A "model unavailable" with a valid key points to the provider or connector, not the model.
3. If it's free quota: don't resend the same request in the same session. Wait for the reset (routines with `limitPolicy: wait` start on their own) or switch to a free from another provider.
4. If the turn stalled mid-work: save the partial results to file, then restart with a new, smaller context, not the same session.
5. If the model stalls only on long tasks: keep that model as a last fallback and split the task into verifiable steps.
6. Verify the restart with a small, concrete step, not with "it should work".

## Rules

- Don't reinstall or reconfigure providers without reason: first distinguish key, provider, and model.
- Don't change an agent's model without saying so: report which model you recommend and why.
- A blocked turn is not a user error: you unblock it, ask only for keys or cost decisions.

## Verification

- A minimal request receives a response from the expected model.
- The resumed work produces a verifiable result (file, test, pages), not just a status message.
- Final report: cause, action taken, outcome, next step.