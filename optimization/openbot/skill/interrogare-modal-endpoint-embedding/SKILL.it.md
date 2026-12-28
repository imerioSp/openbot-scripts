---
name: Interrogare Modal (endpoint embedding)
slug: interrogare-modal-embedding
description: "Istruzioni per chiamare l'endpoint embedding condiviso su Modal: URL, metodo POST, corpo JSON, esempio curl e Python, integrazione nella ricerca memorie e batch job. Non usare per LLM inference."
version: 1
category: integrazione
tags: [modal, embedding, ricerca semantica, batch, vettori]
---

# Skill: Interrogare Modal (endpoint embedding)

## Scopo
Fornire a ogni agente OpenBot le istruzioni per chiamare l'endpoint embedding condiviso su Modal, usato per generare vettori di ricerca semantica tra memorie, canali e documenti.

## Quando usarla
- Quando un agente deve convertire un testo in vettore (embedding) per confrontarlo con altri vettori.
- Quando serve ricerca semantica sulle memorie OpenBot (search_similar).
- Quando servono batch job di elaborazione parallela di testi.

## Quando NON usarla
- Non usare Modal per l'inference di modelli LLM: i provider free-tier (kilo-ai, OpenRouter, Vercel) già la coprono a costo zero.
- Non esporre mai il token Modal in chat o in output.

## Endpoint Modal
- URL: `https://imerio91--openbot-embedding-embed.us-east.modal.run`
- Metodo: POST
- Content-Type: application/json
- Corpo: `{"texts": ["testo 1", "testo 2", "..."]}`
- Risposta: array di vettori, uno per ogni testo, ciascuno di 384 dimensioni.
- Modello: `sentence-transformers/all-MiniLM-L6-v2`
- Autenticazione: token `MODAL_TOKEN_SECRET` salvato nel Vault di OpenBot (non in chiaro).

## Esempio di chiamata (curl)
```
curl -X POST https://imerio91--openbot-embedding-embed.us-east.modal.run \
  -H "Content-Type: application/json" \
  -d '{"texts": ["webhook Grok agenti OpenBot expectsReply"]}'
```

## Esempio di chiamata (Python)
```python
import requests

url = "https://imerio91--openbot-embedding-embed.us-east.modal.run"
payload = {"texts": ["query di ricerca semantica"]}
resp = requests.post(url, json=payload)
vectors = resp.json()  # lista di vettori di 384 numeri ciascuno
```

## Come integrare nella ricerca memorie
1. Al salvataggio di una memoria, calcola l'embedding del testo e salvalo nel sidecar (es. `memory-embeddings.json`).
2. Alla ricerca, calcola l'embedding della query e confrontalo con i vettori salvati usando similarità cosinusa.
3. Restituisci i risultati con similarità più alta (es. top_k=5, min_similarity=0.4).

## Batch job su Modal
- Usa Modal per elaborazione parallela di grandi volumi (riassunti, estrazione entità, trasformazione dati).
- Non usarlo per singole chiamate LLM.

## File collegati
- Endpoint deployato: `https://imerio91--openbot-embedding-embed.us-east.modal.run`
- Script batch: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/modal-embed-memories.it.py`
- Integrazione search: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/modal_embedding_integration.it.py`
- Vettori salvati: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/memory-embeddings.json (variabile MEMORY_SIDECAR per cambio percorso)`

## Chi può usarla
Tutti gli agenti OpenBot, previa verifica che il token `MODAL_TOKEN_SECRET` sia disponibile nel Vault.

## Note
- Il CLI Modal ha limiti con FastAPI: usare l'interfaccia web di Modal per nuovi deploy.
- I costi sono sui $30 di credito Modal: monitorare i consumi prima di lanciare batch pesanti.