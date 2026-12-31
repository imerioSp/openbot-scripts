---
name: OpenRouter free as fallback
description: Configure free OpenRouter models as fallback in OpenCode via a local proxy that rewrites /v1 to /api/v1 and a custom provider in the interface, without modifying the runtime or spending anything.
---

# OpenRouter free as fallback

## Procedure

1. Verify direct access to the OpenRouter API using the key already in the Vault (`OPENROUTER_API_KEY`), without displaying it. Test each `:free` candidate model with a real call and keep only those that respond correctly.
   - Rule: never include untested models or those with 429, timeout, 400 error or empty response.

2. Start a persistent local proxy on `127.0.0.1:8788`.
   - Must forward to `https://openrouter.ai`.
   - Must rewrite the path prefix `/v1` to `/api/v1`.
   - Must preserve the `Authorization` header and other request headers.
   - Rule: do not modify the OpenCode binary or runtime; the proxy is the only path correction.

3. Verify the proxy before touching the configuration.
   - Check that the process is active.
   - Run a test call to the proxy and confirm HTTP 200.
   - Rule: if the proxy does not respond, stop and restore previous state; do not add non-functioning providers.

4. Add OpenRouter as a custom provider from the OpenCode interface, not by manually modifying `opencode.json`.
   - UI path: Server settings > Providers > Custom provider > Add.
   - Name: `openrouter-proxy`.
   - Type: OpenAI-compatible.
   - Base URL: `http://127.0.0.1:8788/v1`.
   - API key: select `OPENROUTER_API_KEY` from the Vault; do not paste it in clear text.
   - Models: only the already tested and working `:free` models.
   - Rule: a hand-written entry in the file is not read without restart and without encrypted secret; always use the UI.

5. Present the elements in copyable format: provider name, type, base URL, reference to the key in the Vault and exact list of models.
   - Rule: never expose the actual key value.

6. Verify that the provider appears in the catalog (`list_models`).
   - If it does not appear, the runtime loads providers at startup and does not update dynamically.
   - Rule: do not restart the main process without explicit user OK, because it interrupts running agents in production.

7. Test each model through the runtime, not just via curl or proxy.
   - Use the format `openrouter-proxy/<model>`.
   - Accept only models that return a valid response.
   - Rule: exclude models with rate limit, timeout or 400 error, even if they work via direct API.

8. Update agent chains only after runtime verification.
   - Add working models as fallbacks.
   - Keep existing operational chains unchanged until the new provider is confirmed in the catalog.
   - Rule: no expense; use only `:free` models.

9. Keep the proxy running.
   - Check periodically that the process is running and returns HTTP 200.
   - Rule: if the proxy stops, `openrouter-proxy` models become unusable; do not remove existing fallbacks before confirming restoration.
---

## Expected result

Free OpenRouter models become available as central fallbacks, reducing load on other free providers, without modifying the runtime and without costs.

## Verification

- Proxy active and HTTP 200 test.
- `openrouter-proxy` provider visible in the catalog.
- Each model added tested with valid response via runtime.
- Chains updated only after verification.
- No keys or secrets exposed.