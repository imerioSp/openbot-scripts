---
name: Test live provider and model
description: "Verifies in a few minutes that an AI provider or model
  actually responds with the configured key: key presence, minimal real
  call, response and model name check, handling of anomalous model
  IDs in the catalog, and report with outcome. Use it when you change model or
  provider, a key is suspicious, an agent stalls, or the catalog shows
  odd model IDs."
---

# Test live provider and model

## Goal

Quickly distinguish three cases: missing or wrong key, right provider but wrong or failing model, or everything working. No theoretical tests: one minimal real call.

## Workflow

1. **Identify the expected configuration**
   - Exact provider, exact model id (with possible variant), connected account.
   - Watch out for similar names: a provider may host models with a different prefix. Verify the id in the catalog (`openbot.list_models`) before the test.
   - **Anomalous IDs in the catalog**: if an ID appears corrupted (altered prefix, odd characters), don't fix the data right away. Try both forms in the runtime: they often reach the same model and it's just a display bug.
   - **Correction**: in Server settings > Providers modify only the ID that the runtime doesn't resolve, for example a name truncated by one character. Leave the other IDs unchanged, even if the catalog displays them badly.

2. **Verify the key**
   - Keys and accounts are read from the OpenBot Vault or from configured providers (`openbot.list_api_keys`), never from chat or text files.
   - Never print the key, not even partially: report only present/absent and the account.

3. **Minimal real call**
   - A very short prompt ("respond only with OK") on the indicated model.
   - Record: latency, response, and any full textual error (401/403 = key; 404 = model or base URL; 429 = limit/quota; timeout = network).
   - Also check the content: a 200 with an empty response (reasoning consuming all the tokens) is a practical failure, not an OK.
   - If the provider has a listing endpoint, verify the model appears in it.

4. **Use-case test**
   - A second small but typical call (e.g. a tool call or structured JSON) only if the model is meant for that.
   - Check that the response comes from the right model: some gateways silently remap to a default.

5. **Report**
   - Outcome: OK / key / model / quota / network.
   - Provider, model, account, latency.
   - If it fails: the exact error message and the proposed fix (new key, another model, another provider, ID to correct in Server settings > Providers).
   - If it works: whether it's a good primary candidate or only a fallback.
   - If the catalog shows an anomalous ID but the runtime responds with both forms, report it as a display bug: don't propose data changes.

## Rules

- Never test against external services with side effects: only read or minimal generation calls.
- Don't paste keys into commands, logs, or the report.
- If the provider is at the free pool limit, say so: a test "failed" due to quota doesn't mean a broken key. Even a "free" model can answer 429 due to a daily limit or exhausted quota.
- For reasoning models, set a sufficient output budget in the test: otherwise the model can spend all the tokens on reasoning and return empty content.
- Don't change the provider configuration without explicit confirmation: in Server settings > Providers correct only the ID the runtime doesn't resolve.

## Success verification

There is a successful real call on the indicated model, or a reproduced error with its exact cause and the proposed fix.