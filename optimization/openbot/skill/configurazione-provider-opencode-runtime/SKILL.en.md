---
name: Configurazione provider OpenCode runtime
description: Configures and verifies a provider in the OpenCode runtime and in the
  OpenBot catalog, adding the server credentials and testing access with
  a model. Use it when a provider must be enabled, exposed to agents, or shows
  unavailable in the runtime.
---

## Procedure

1. **Declare the action**
   - Before modifying, explain in one line what you will do and which file or interface you will touch.
   - Rule: do not modify the configuration without warning, because the user must be able to confirm the impact.

2. **Recover the credential securely**
   - Obtain the provider key or token from a secure source (vault or secrets module). Do not copy it into chat, logs, commits or output.
   - For a custom provider in the OpenBot catalog, have the key entered in Server settings → Providers: do not ask for it in chat.
   - Rule: never expose the credential, because credentials must not be disclosed.

3. **Configure the provider in the OpenCode runtime**
   - Modify `/data/.config/opencode/opencode.json` by adding or updating the provider section with the required server credentials. Apply a minimal change and preserve the existing JSON structure.
   - Rule: insert the credential in the runtime's server configuration file, not only in the per-agent vault, because the OpenCode runtime reads credentials from the server configuration file.

4. **Expose the provider in the OpenBot catalog**
   - Do not write `openbot-custom-providers-v1.json` from shell: keys are encrypted by the secure storage and you risk breaking existing providers.
   - Have the provider added from Server settings → Providers (owner/admin only) with base URL and models, attaching the key from the Vault.
   - Rule: go through the interface, because only the app encrypts the key correctly and preserves the other providers.

5. **Restart the OpenCode runtime**
   - Restart OpenBot/OpenCode after every endpoint change.
   - Rule: until restart, `openbot.list_models` shows `models: []` and the provider cannot be assigned to agents, because OpenCode loads the last change only on restart or at the end of the current turn.

6. **Verify provider visibility**
   - Run `opencode models` and check that the provider and its models are listed. If useful, filter: `opencode models | grep <provider>`.
   - Also check `openbot.list_models`: the custom provider must appear with its models, not `models: []`.
   - Decision: if the provider does not appear, verify JSON syntax and structure and the required fields before repeating the test, because a malformed configuration prevents the runtime from loading the provider.

7. **Assign to agents only after loading**
   - Assign the provider only when models are visible; first check how many models the agent's chain already has.
   - Rule: do not insert a temporary or expiring provider into a full chain without explicit request, because it requires replacing an already tested model and programming the removal before expiry.

8. **Test with a real call**
   - Make a real call to a small/economic model of the provider (preferably free) with a minimal prompt.
   - Decision: if the provider is visible but the model returns a provider error, retry with another small model of the same provider, because the error may depend on the single model and not on the key's validity.
   - Rule: do not declare the key invalid after a single failure on a specific model, because a second confirmation on the same provider is needed.

## Expected result
- Report a single line with: test outcome (provider visible/not visible in runtime and catalog, model tested, OK response or error) and path of the updated configuration, without showing the credential value.

## Check
- `opencode models` lists the expected provider.
- `openbot.list_models` shows the custom provider with the loaded models.
- A real call to a small model of the provider returns a valid response.
- No credential appears in chat, logs or output.