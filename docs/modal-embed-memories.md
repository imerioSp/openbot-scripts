# optimization/openbot/scripts/modal-embed-memories.py

**Scopo:** rigenerare gli embedding di tutte le memorie OpenBot tramite l'endpoint Modal condiviso e salvarli in un sidecar JSON locale, per abilitare la ricerca per similarità.

Batch job che chiama l'endpoint Modal embedding condiviso (POST JSON `{"texts": [...]}`), salvando i vettori in un sidecar JSON keyed per memory ID. Usa il modello `sentence-transformers/all-MiniLM-L6-v2` (vettori 384 dimensioni).

## Dipendenze

- Python 3.10+ (solo libreria standard)
- Variabile d'ambiente `MODAL_EMBEDDING_URL` (opzionale, default l'endpoint condiviso)
- Token Modal `MODAL_TOKEN_SECRET` nel Vault (non esporre in chat)

## Uso

```bash
MODAL_EMBEDDING_URL=https://imerio91--openbot-embedding-embed.us-east.modal.run python3 optimization/openbot/scripts/modal-embed-memories.py memorie.json
```

### Passi

1. Recupera tutte le memorie (via mem0 MCP in `execute`) e salvale in un file JSON di input (es. `memorie.json`).
2. Lancia lo script passando il file JSON: restituisce un sidecar con i vettori.

Il sidecar predefinito è `memory-embeddings.json` nella cartella dello script. Le memorie già presenti nel sidecar vengono saltate (idempotente).

### Esempio

```bash
# Recupera le memorie (da execute con openbot.search_memories), poi:
python3 optimization/openbot/scripts/modal-embed-memories.py memorie.json
# Output: Embeddati N nuovi vettori, M saltati. Sidecar: ... (N voci totali)
```

### Output

- `memory-embeddings.json`: sidecar `{ id_memoria: { "vector": [...], "dimension": 384 } }`

### Quando NON usarlo

- Non per inference LLM (già coperti da kilo-ai, OpenRouter, Vercel a costo zero).
- Non per dati sensibili: l'endpoint è condiviso, usa solo memorie non private.

### Uscita

- `0` completato
- `1` errore (file mancante, endpoint non raggiungibile)
