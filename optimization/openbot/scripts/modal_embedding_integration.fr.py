"""Intégration de l'endpoint Modal Embedding avec le flux OpenBot search_memories.

Fournit des fonctions pour :
- calculer et enregistrer l'embedding d'une mémoire lorsqu'elle est ajoutée (add_memory)
- rechercher des mémoires par similarité cosinus lors de search_memories
- gérer le sidecar JSON qui associe memory ID -> vecteur

Usage :
    from modal_embedding_integration import MemoryEmbeddingStore

    store = MemoryEmbeddingStore()

    # Au moment d'enregistrer une nouvelle mémoire :
    store.save_embedding(memory_id, texte_memoire)

    # Lors de la recherche :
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
    """Appelle l'endpoint Modal embedding et renvoie la liste de vecteurs."""
    if not MODAL_URL:
        raise RuntimeError("Définir MODAL_EMBEDDING_URL avec l'endpoint embedding à utiliser.")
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
        raise RuntimeError(f"Erreur endpoint Modal {e.code} : {body}") from e
    return data["vectors"]


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """Similarité cosinus entre deux vecteurs."""
    dot = sum(x * y for x, y in zip(a, b, strict=True))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def load_sidecar(path: str = SIDECAR_PATH) -> dict:
    """Charge le sidecar des vecteurs (id mémoire -> {vector, dimension})."""
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_sidecar(data: dict, path: str = SIDECAR_PATH) -> None:
    """Enregistre le sidecar des vecteurs."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


class MemoryEmbeddingStore:
    """Gestionnaire de vecteurs mémoire : stockage, recherche par similarité."""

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
        """Calcule l'embedding d'un texte de mémoire et l'enregistre dans le sidecar."""
        vectors = embed_texts([text])
        vec = vectors[0]
        data = self._load()
        data[memory_id] = {"vector": vec, "dimension": len(vec)}
        self._save(data)
        return vec

    def save_embeddings_batch(self, items: list[tuple[str, str]]) -> None:
        """Calcule et enregistre les embeddings d'une liste de (memory_id, texte)."""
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
        """Recherche les mémoires les plus proches de la query par similarité cosinus.

        Renvoie une liste de dicts avec les clés : memory_id, similarity, vector, dimension.
        Triée par similarité décroissante.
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
        """Vérifie si une mémoire a déjà un vecteur dans le sidecar."""
        return memory_id in self._load()

    def stats(self) -> dict:
        """Renvoie des statistiques sur le sidecar."""
        data = self._load()
        return {"total_vectors": len(data), "sidecar_path": self.sidecar_path}


if __name__ == "__main__":
    import sys

    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip())
        print("usage : modal_embedding_integration.py [-h] [query]")
        raise SystemExit(0)

    store = MemoryEmbeddingStore()
    print("Stats du sidecar :", store.stats())

    if len(sys.argv) > 1:
        query = sys.argv[1]
        risultati = store.search_similar(query, top_k=5)
        print(f"\nRésultats pour '{query}' :")
        for r in risultati:
            print(f"  {r['memory_id']}  sim={r['similarity']:.4f}  dim={r['dimension']}")
