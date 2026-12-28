---
name: Modal verification and configuration
description: "Verify and configure Modal when the CLI is not compatible: check the key in the vault, use the web interface for endpoints and tests, and validate inference and batch processing."
---

# Modal verification and configuration

## When to use
Use this procedure when Modal's CLI deployment hits compatibility issues (e.g. Python 3.12, FastAPI entrypoints) or when you need to test inference models and batch processing without relying on the CLI.

## Procedure

1. **Verify the Modal key in the vault**
   - Check that the Modal key is present in the user profile vault.
   - If missing, ask the user or have them sign in at modal.com.
   - Never expose the key in chat.

2. **Verify Modal account status**
   - Access the Modal web dashboard with the verified key.
   - Confirm there are no already-deployed apps or endpoints in conflict.

3. **Choose CLI or web interface**
   - If the `modal` CLI runs without entrypoint or Python version errors, use `modal deploy` or `modal serve`.
   - If the CLI reports compatibility errors (e.g. "no entrypoints", Python 3.12, FastAPI), switch to Modal's web interface (modal.com) to create endpoints and test models.

4. **Create endpoint or function via the web interface**
   - In the Modal dashboard, create the endpoint for model inference, batch job or shared embedding.
   - Configure the required runtime and dependencies.

5. **Test the end-to-end flow**
   - Invoke the created endpoint and verify it responds correctly.
   - If the flow includes OpenBot, verify the payload arrives and the signature (HMAC or "Use the sender's secret") is configured.

6. **Document results and evaluate cost/benefit**
   - Compare Modal consumption and costs with current free-tier providers.
   - Decide whether to apply Modal to new flows or limit it to the already-working webhook.

## Rules
- Always verify the Modal key in the vault before proceeding → avoids authentication failures and accidental secret exposure.
- Do not use the CLI if it reports entrypoint or Python version errors → deployment would fail and require complex workarounds.
- Prefer the web interface when the CLI is not compatible → allows testing inference and batch even without CLI deployment.
- Never expose tokens or keys in chat → protects account credentials.
- Compare costs and integration with free-tier providers before extending Modal usage → avoids unnecessary spend without measurable benefits.

## Expected result and verification
- The Modal key is verified and active on the correct profile.
- The Modal endpoint or function is created (via CLI if compatible, otherwise via web interface).
- A test call to the endpoint returns a 200 response and the payload reaches its destination.
- Estimated costs are compared with free-tier providers and documented.
