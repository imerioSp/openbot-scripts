#!/usr/bin/env python3
"""Modal batch job: re-runs embeddings for all OpenBot memories.

Reads memories from an input JSON file (produced via mem0 MCP),
calls the Modal embedding endpoint for each text and saves the vectors
to a sidecar JSON file keyed by memory ID.

Usage:
    # 1) Retrieve all memories (via mem0 MCP in execute) and save to memorie.json
    # 2) MODAL_EMBEDDING_URL=... python3 modal-embed-memories.py memorie.json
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
    "openbot_io", os.path.join(_HERE, "..", "..", "..", "common") + "/openbot_io.en.py"
)
assert _openbot_io_spec is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
_openbot_io_spec.loader.exec_module(openbot_io)
from openbot_io import atomic_write_text

# Default sidecar next to the script (not in the public repo, ignored by git).
# Override via the MEMORY_SIDECAR or MEMORY_EMBEDDINGS_SIDECAR environment variables.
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
        raise RuntimeError("Set MODAL_EMBEDDING_URL with the embedding endpoint to use.")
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
        raise RuntimeError(f"Modal endpoint error {e.code}: {body}") from e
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

    print(f"Memories to process: {len(memories)}")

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
            print(f"  Embedded {nuovi} new (skipped {saltati})")
            batch_texts = []
            batch_ids = []

    if batch_texts:
        vectors = embed_texts(batch_texts)
        for mid_i, vec in zip(batch_ids, vectors, strict=True):
            sidecar[mid_i] = {"vector": vec, "dimension": len(vec)}
            nuovi += 1
        save_sidecar(MEMORY_SIDECAR, sidecar)
        print(f"  Embedded remainder: {len(batch_texts)}")

    save_sidecar(MEMORY_SIDECAR, sidecar)
    print(f"\nDone: {nuovi} new vectors, {saltati} skipped.")
    print(f"Sidecar: {MEMORY_SIDECAR} ({len(sidecar)} total entries)")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip())
        print("usage: modal-embed-memories.py [-h] <memories_file.json>")
        raise SystemExit(0)
    if len(sys.argv) < 2:
        print("Usage: python3 modal-embed-memories.py <memories_file.json>")
        sys.exit(1)
    main(sys.argv[1])
