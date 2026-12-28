# optimization/openbot/scripts/modal_embedding_integration.it.py

**Scopo:** integrare l'endpoint Modal Embedding con il flusso OpenBot `search_memories` (salvataggio embedding e ricerca per similarità).

Modulo Python che fornisce `MemoryEmbeddingStore` per calcolare e salvare l'embedding di una memoria al salvataggio (`add_memory`) e cercare memorie per similarità coseno alla ricerca (`search_memories`).

## Dipendenze

- Python 3.10+ (solo libreria standard)
- Variabile d'ambiente `MODAL_EMBEDDING_URL` (obbligatoria: URL dell'endpoint embedding Modal)
- Token Modal `MODAL_TOKEN_SECRET` nel Vault (non esporre in chat)

## Uso

```python
from modal_embedding_integration import MemoryEmbeddingStore

store = MemoryEmbeddingStore()

# Al salvataggio di una nuova memoria:
store.save_embedding(memory_id, testo_memoria)

# Alla ricerca per similarità:
risultati = store.search_similar(query, top_k=5)
```

### Classe MemoryEmbeddingStore

| Metodo | Descrizione |
|---|---|
| `save_embedding(memory_id, text)` | Calcola l'embedding del testo e lo salva nel sidecar |
| `save_embeddings_batch(items)` | Embedding batch per lista di `(memory_id, testo)` |
| `search_similar(query, top_k=5, min_similarity=0.0)` | Cerca memorie simili per similarità cosinusa |
| `has_embedding(memory_id)` | Verifica se una memoria ha già un vettore |
| `stats()` | Statistiche sul sidecar (totale vettori, percorso) |

Il sidecar predefinito è `memory-embeddings.json` (o variabile `MEMORY_EMBEDDINGS_SIDECAR`).

### Esempi (da riga di comando)

```bash
python3 optimization/openbot/scripts/modal_embedding_integration.it.py  # stampa statistiche del sidecar
python3 optimization/openbot/scripts/modal_embedding_integration.it.py "cerca memorie su X"  # top 5 simili
```

### Quando NON usarlo

- Non per inference LLM.
- Non per dati sensibili sul endpoint condiviso.

### Uscita

- `0` ok
- `1` errore di rete o argomenti
