#!/usr/bin/env python3
"""Modal-Batch-Job: führt die Embeddings für alle OpenBot-Memories erneut aus.

Liest die Memories aus einer Eingabe-JSON-Datei (erzeugt über mem0 MCP),
ruft für jeden Text den Modal-Embedding-Endpoint auf und speichert die
Vektoren in einer Sidecar-JSON-Datei mit Memory-ID als Schlüssel.

Verwendung:
    # 1) Alle Memories abrufen (über mem0 MCP in execute) und in memories.json speichern
    # 2) MODAL_EMBEDDING_URL=... python3 modal-embed-memories.py memories.json
"""

import json
import os
import sys
import urllib.error
import urllib.request

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
sys.path.insert(0, os.path.join(_HERE, "..", "..", "..", "common"))
import importlib.util

_openbot_io_spec = importlib.util.spec_from_file_location(
    "openbot_io", os.path.join(_HERE, "..", "..", "..", "common") + "/openbot_io.de.py"
)
assert _openbot_io_spec is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
_openbot_io_spec.loader.exec_module(openbot_io)
from openbot_io import atomic_write_text

# Standard-Sidecar neben dem Skript (nicht im öffentlichen Repo, von git ignoriert).
# Überschreiben über die Umgebungsvariablen MEMORY_SIDECAR oder MEMORY_EMBEDDINGS_SIDECAR.
MEMORY_SIDECAR = os.environ.get(
    "MEMORY_SIDECAR",
    os.environ.get(
        "MEMORY_EMBEDDINGS_SIDECAR",
        os.path.join(_HERE, "memory-embeddings.json"),
    ),
)
MODAL_URL = os.environ.get("MODAL_EMBEDDING_URL", "").strip()
BATCH_SIZE = 20


def embed_texts(texts):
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


def load_sidecar(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_sidecar(path, data):
    atomic_write_text(path, json.dumps(data, ensure_ascii=False, indent=2))


def main(input_path):
    with open(input_path, "r", encoding="utf-8") as f:
        memories = json.load(f)

    print(f"Zu verarbeitende Memories: {len(memories)}")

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
            for mid_i, vec in zip(batch_ids, vectors, strict=True):
                sidecar[mid_i] = {"vector": vec, "dimension": len(vec)}
                nuovi += 1
            save_sidecar(MEMORY_SIDECAR, sidecar)
            print(f"  {nuovi} neue eingebettet ({saltati} übersprungen)")
            batch_texts = []
            batch_ids = []

    if batch_texts:
        vectors = embed_texts(batch_texts)
        for mid_i, vec in zip(batch_ids, vectors, strict=True):
            sidecar[mid_i] = {"vector": vec, "dimension": len(vec)}
            nuovi += 1
        save_sidecar(MEMORY_SIDECAR, sidecar)
        print(f"  Rest eingebettet: {len(batch_texts)}")

    save_sidecar(MEMORY_SIDECAR, sidecar)
    print(f"\nFertig: {nuovi} neue Vektoren, {saltati} übersprungen.")
    print(f"Sidecar: {MEMORY_SIDECAR} ({len(sidecar)} Einträge insgesamt)")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip())
        print("Verwendung: modal-embed-memories.py [-h] <memories_datei.json>")
        raise SystemExit(0)
    if len(sys.argv) < 2:
        print("Verwendung: python3 modal-embed-memories.py <memories_datei.json>")
        sys.exit(1)
    main(sys.argv[1])
