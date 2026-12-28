---
name: Querying Modal (embedding endpoint)
slug: interrogare-modal-embedding
description: "Instructions for calling the shared embedding endpoint on Modal: URL, POST method, JSON body, curl and Python example, integration into memory search and batch jobs. Do not use for LLM inference."
version: 1
category: integration
tags: [modal, embedding, semantic search, batch, vectors]
---

# Skill: Querying Modal (embedding endpoint)

## Purpose

Provide every OpenBot agent with the instructions for calling the shared embedding endpoint on Modal, used to generate semantic search vectors across memories, channels and documents.

## When to use it

- When an agent must convert a text into a vector (embedding) to compare it with other vectors.
- When semantic search over OpenBot memories is needed (search_similar).
- When batch jobs for parallel processing of texts are needed.

## When NOT to use it

- Do not use Modal for LLM model inference: the free-tier providers (kilo-ai, OpenRouter, Vercel) already cover it at zero cost.
- Never expose the Modal token in chat or in output.

## Modal endpoint

- URL: `https://imerio91--openbot-embedding-embed.us-east.modal.run`
- Method: POST
- Content-Type: application/json
- Body: `{"texts": ["testo 1", "testo 2", "..."]}`
- Response: array of vectors, one per text, each 384 dimensions.
- Model: `sentence-transformers/all-MiniLM-L6-v2`
- Authentication: `MODAL_TOKEN_SECRET` token saved in OpenBot's Vault (not in plaintext).

## Call example (curl)

```
curl -X POST https://imerio91--openbot-embedding-embed.us-east.modal.run \
  -H "Content-Type: application/json" \
  -d '{"texts": ["webhook Grok agenti OpenBot expectsReply"]}'
```

## Call example (Python)

```python
import requests

url = "https://imerio91--openbot-embedding-embed.us-east.modal.run"
payload = {"texts": ["query di ricerca semantica"]}
resp = requests.post(url, json=payload)
vectors = resp.json()  # lista di vettori di 384 numeri ciascuno
```

## How to integrate into memory search

1. When saving a memory, compute the text's embedding and save it in the sidecar (e.g. `memory-embeddings.json`).
2. When searching, compute the query's embedding and compare it with the saved vectors using cosine similarity.
3. Return the results with the highest similarity (e.g. top_k=5, min_similarity=0.4).

## Batch jobs on Modal

- Use Modal for parallel processing of large volumes (summaries, entity extraction, data transformation).
- Do not use it for single LLM calls.

## Related files

- Deployed endpoint: `https://imerio91--openbot-embedding-embed.us-east.modal.run`
- Batch script: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/modal-embed-memories.en.py`
- Search integration: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/modal_embedding_integration.en.py`
- Saved vectors: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/memory-embeddings.json (MEMORY_SIDECAR variable for path changes)`

## Who can use it

All OpenBot agents, after verifying that the `MODAL_TOKEN_SECRET` token is available in the Vault.

## Notes

- The Modal CLI has limitations with FastAPI: use Modal's web interface for new deployments.
- Costs are on the $30 of Modal credit: monitor consumption before launching heavy batches.
