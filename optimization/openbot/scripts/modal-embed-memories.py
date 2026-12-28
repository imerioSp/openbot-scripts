#!/usr/bin/env python3
"""Batch job Modal: riesegue embeddings su tutte le memorie OpenBot.

Legge le memorie da un file JSON di input (prodotto via mem0 MCP),
chiama l'endpoint Modal embedding per ogni testo e salva i vettori in un
file sidecar JSON keyed per memory ID.

Uso:
    # 1) Recupera tutte le memorie (via mem0 MCP in execute) e salva in memorie.json
    # 2) MODAL_EMBEDDING_URL=... python3 modal-embed-memories.py memorie.json
"""

import json
import os
import sys
import urllib.request
import urllib.error

# Sidecar di default accanto allo script (non nel repo pubblico, ignorato da git).
# Override tramite variabili d'ambiente MEMORY_SIDECAR o MEMORY_EMBEDDINGS_SIDECAR.
MEMORY_SIDECAR = os.environ.get(
    "MEMORY_SIDECAR",
    os.environ.get(
        "MEMORY_EMBEDDINGS_SIDECAR",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "memory-embeddings.json"),
    ),
)
MODAL_URL = os.environ.get(
    "MODAL_EMBEDDING_URL",
    "https://imerio91--openbot-embedding-embed.us-east.modal.run",
)
BATCH_SIZE = 20


def embed_texts(texts):
    payload = json.dumps({"texts": texts}).encode("utf-8")
    req = urllib.request.Request(
        MODAL_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Modal endpoint errore {e.code}: {body}") from e
    return data["vectors"]


def load_sidecar(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_sidecar(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def main(input_path):
    with open(input_path, "r", encoding="utf-8") as f:
        memories = json.load(f)

    print(f"Memorie da processare: {len(memories)}")

    sidecar = load_sidecar(MEMORY_SIDECAR)
    nuovi = 0
    saltati = 0
    batch_texts = []
    batch_ids = []

    for m in memories:
        mid = m.get("id")
        text = m.get("memory", "")
        if not text or not mid:
            saltati += 1
            continue
        if mid in sidecar:
            saltati += 1
            continue
        batch_texts.append(text)
        batch_ids.append(mid)

        if len(batch_texts) >= BATCH_SIZE:
            vectors = embed_texts(batch_texts)
            for mid_i, vec in zip(batch_ids, vectors):
                sidecar[mid_i] = {"vector": vec, "dimension": len(vec)}
                nuovi += 1
            save_sidecar(MEMORY_SIDECAR, sidecar)
            print(f"  Embeddati {nuovi} nuovi (saltati {saltati})")
            batch_texts = []
            batch_ids = []

    if batch_texts:
        vectors = embed_texts(batch_texts)
        for mid_i, vec in zip(batch_ids, vectors):
            sidecar[mid_i] = {"vector": vec, "dimension": len(vec)}
            nuovi += 1
        save_sidecar(MEMORY_SIDECAR, sidecar)
        print(f"  Embeddati residuo: {len(batch_texts)}")

    save_sidecar(MEMORY_SIDECAR, sidecar)
    print(f"\nCompletato: {nuovi} nuovi vettori, {saltati} saltati.")
    print(f"Sidecar: {MEMORY_SIDECAR} ({len(sidecar)} voci totali)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python3 modal-embed-memories.py <file_memorie.json>")
        sys.exit(1)
    main(sys.argv[1])
