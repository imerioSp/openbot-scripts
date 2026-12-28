---
name: Free AI offers research
description: Periodically searches for promotions, free tiers, and codes for AI
  models (reasoning, coding, video, images) on official sources, Reddit, and
  MCP connectors, verifies prices, and assesses whether to update agents'
  providers. Use it when you need to run the offers research routine or replace
  a model in error.
---

# Procedure

1. **Set up the search.** Search for active offers on free AI models useful for agents (reasoning, coding, vision, images, video) on official sources, Reddit, and available MCP connectors (model catalogs, aggregators, integration platforms). Use first the mnfst/awesome-free-llm-apis catalog (webfetch on https://raw.githubusercontent.com/mnfst/awesome-free-llm-apis/main/README.md): lists of permanent free providers, RPM/RPD/TPD limits, and Base URL, to verify presence and list of free models. Then web search and connectors for more recent offers; open the browser only if the connector is not enough. Rule: treat Reddit as a lead and not as proof, because offers change and posts go stale.

2. **Gather for each candidate** provider, included models, limits and quota, reset, account requirements (age, card, verification), who provides the free tier, expiry or trial, API compatibility, and allowed usage type. Always open the official price/free tier page and the documentation. Rule: verify the price on the official page and do not trust only the `free` tier, because it may be withdrawn or show a pay-as-you-go price list.

3. **Classify the offer**: real free, trial, plan requiring card, one-time discount, or subscription. Distinguish what is usable via API from subscriptions designed for people. Rule: discard or mark as excluded what is not an API for agents, because it is not integrable.

4. **Assess suitability**: provider reliability, quota stability, privacy (third parties), latency, quality for reasoning/coding/vision/images/video, and setup cost. Assign a role: primary, fallback, or additional pool. Rule: without a real proof, propose an offer as fallback and not as primary, because stability is not guaranteed.

5. **Check the current state** before changing: configured providers and models, keys present (without reading their value), recent errors. If a model in use gives rate limit, overload, or credit exhausted, switch to the current fallback and report the substitution. Rule: `model unavailable` often indicates key or provider, not the model, so check both.

6. **Ask ok before touching accounts or keys.** Do not create accounts, do not paste keys in chat, use the secure module. If a key is missing, explain how to get it and stop. Rule: propose accounts or keys only with the user's explicit ok, because they are their actions.

7. **Apply only what is approved**: update the agents' provider and model configuration with the available configuration tool, then make a short test call. If the model may block long turns, use it only for short and isolated tasks and save partial results to file at every step. Rule: if a turn gets stuck, do not repeat the same request in the same session; open a new session or switch to a working free model, because the stuck context does not unstick itself.

8. **Close the round**: if there is nothing new and no errors, do nothing else; otherwise report in a single message offers, assessment, actions, and blocks.

# How the user wants the result

- Concise answer in English, with a table: offer, what it gives, agents/user, source.
- Only verified offers: clearly distinguish real free, trial, and plans requiring card; indicate what was not verified.
- For each action: what was done, what is awaiting ok, which key or account is needed (never the key value).
- If there was a substitution due to error, indicate the replaced model and the fallback used.
- A single message; no noise if there is no news.

# How to check

- Every offer has an official URL and the price was read there.
- The classification (free/trial/card/subscription) is explicit.
- No configuration was changed without ok; no key appears in chat.
- If a long turn was interrupted, partial files exist and a new session or a fallback was used.
- If there is no news or errors, the final answer is `no action`.