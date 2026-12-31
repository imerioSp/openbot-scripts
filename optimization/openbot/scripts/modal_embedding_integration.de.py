"""Integration des Modal-Embedding-Endpoints mit dem OpenBot-Flow search_memories.

Bereitgestellt werden Funktionen zum:
- Berechnen und Speichern des Embeddings einer Memory beim Hinzufügen (add_memory)
- Suchen von Memories nach Cosinus-Ähnlichkeit bei search_memories
- Verwalten des JSON-Sidecars, der memory ID -> Vektor zuordnet

Verwendung:
    from modal_embedding_integration import MemoryEmbeddingStore

    store = MemoryEmbeddingStore()

    # Beim Speichern einer neuen Memory:
    store.save_embedding(memory_id, memory_text)

    # Bei der Suche:
    risultati = store.search_similar(query, top_k=5)
"""

from __future__ import annotations

import json
import math
import os
import urllib.error
import urllib.request

MODAL_URL = os.environ.get("MODAL_EMBEDDING_URL", "").strip()
SIDECAR_PATH = os.environ.get("MEMORY_EMBEDDINGS_SIDECAR", "memory-embeddings.json")
BATCH_SIZE = 20


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Ruft den Modal-Embedding-Endpoint auf und gibt die Liste der Vektoren zurück."""
    if not MODAL_URL:
        raise RuntimeError("Setze MODAL_EMBEDDING_URL auf den zu verwendenden Embedding-Endpoint.")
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
        body = e.read().decode("utf-8", errors="replace")[:200]
        raise RuntimeError(f"Modal-Endpoint-Fehler {e.code}: {body}") from e
    return data["vectors"]


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """Cosinus-Ähnlichkeit zwischen zwei Vektoren."""
    dot = sum(x * y for x, y in zip(a, b, strict=True))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def load_sidecar(path: str = SIDECAR_PATH) -> dict:
    """Lädt den Vektor-Sidecar (memory-id -> {vector, dimension})."""
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_sidecar(data: dict, path: str = SIDECAR_PATH) -> None:
    """Speichert den Vektor-Sidecar."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


class MemoryEmbeddingStore:
    """Memory-Vektor-Manager: Speicherung, Suche nach Ähnlichkeit."""

    def __init__(self, sidecar_path: str | None = None):
        self.sidecar_path = sidecar_path or SIDECAR_PATH
        self._cache: dict | None = None

    def _load(self) -> dict:
        if self._cache is None:
            self._cache = load_sidecar(self.sidecar_path)
        return self._cache

    def _save(self, data: dict) -> None:
        save_sidecar(data, self.sidecar_path)
        self._cache = data

    def save_embedding(self, memory_id: str, text: str) -> list[float]:
        """Berechnet das Embedding eines Memory-Texts und speichert es im Sidecar."""
        vectors = embed_texts([text])
        vec = vectors[0]
        data = self._load()
        data[memory_id] = {"vector": vec, "dimension": len(vec)}
        self._save(data)
        return vec

    def save_embeddings_batch(self, items: list[tuple[str, str]]) -> None:
        """Berechnet und speichert Embeddings für eine Liste von (memory_id, text)."""
        data = self._load()
        to_embed = [(mid, txt) for mid, txt in items if mid not in data]
        for i in range(0, len(to_embed), BATCH_SIZE):
            batch = to_embed[i : i + BATCH_SIZE]
            texts = [txt for _, txt in batch]
            vectors = embed_texts(texts)
            for (mid, _), vec in zip(batch, vectors, strict=True):
                data[mid] = {"vector": vec, "dimension": len(vec)}
            self._save(data)

    def search_similar(self, query: str, top_k: int = 5, min_similarity: float = 0.0) -> list[dict]:
        """Sucht die zur query am ähnlichsten Memories per Cosinus-Ähnlichkeit.

        Gibt eine Liste von dicts mit den Schlüsseln memory_id, similarity, vector,
        dimension zurück. Sortiert absteigend nach Ähnlichkeit.
        """
        data = self._load()
        if not data:
            return []

        query_vec = embed_texts([query])[0]

        scored = []
        for mid, entry in data.items():
            vec = entry["vector"]
            sim = cosine_similarity(query_vec, vec)
            if sim >= min_similarity:
                scored.append(
                    {
                        "memory_id": mid,
                        "similarity": round(sim, 4),
                        "dimension": entry.get("dimension", len(vec)),
                    }
                )

        scored.sort(key=lambda x: x["similarity"], reverse=True)
        return scored[:top_k]

    def has_embedding(self, memory_id: str) -> bool:
        """Prüft, ob eine Memory bereits einen Vektor im Sidecar hat."""
        return memory_id in self._load()

    def stats(self) -> dict:
        """Gibt Statistiken zum Sidecar zurück."""
        data = self._load()
        return {"total_vectors": len(data), "sidecar_path": self.sidecar_path}


if __name__ == "__main__":
    import sys

    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip())
        print("Verwendung: modal_embedding_integration.py [-h] [query]")
        raise SystemExit(0)

    store = MemoryEmbeddingStore()
    print("Sidecar-Statistiken:", store.stats())

    if len(sys.argv) > 1:
        query = sys.argv[1]
        risultati = store.search_similar(query, top_k=5)
        print(f"\nErgebnisse für '{query}':")
        for r in risultati:
            print(f"  {r['memory_id']}  sim={r['similarity']:.4f}  dim={r['dimension']}")
