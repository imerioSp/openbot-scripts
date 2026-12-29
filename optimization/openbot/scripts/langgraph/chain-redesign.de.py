#!/usr/bin/env python3
"""langgraph-Skript: Redesign von Agenten-Chains als Graphen mit begrenzten Retries.

Organisiert die Modell-Chains der Agenten als gerichtete azyklische Graphen
(DAG) mit begrenzten Retries neu und reduziert so redundante API-Aufrufe und Tokenverbrauch.

Usage:
    python chain-redesign.py
    # or via routine: openbot.run_routine langgraph-ridisegno-chain
"""

import json
import os
import sys
from datetime import datetime

AGENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR", "/data/OpenBot/Shared")

RUN_DATE = datetime.now().strftime("%Y-%m-%d")


def load_agent_chains():
    """Lädt die Agenten-Chains aus den Konfigurationsdateien."""
    chains = []
    backup_dir = os.path.join(AGENT_DIR, "backup-agents-2026-12-19.json")
    if os.path.exists(backup_dir):
        with open(backup_dir, "r") as f:
            data = json.load(f)
            chains = data.get("chains", [])
    return chains


def redesign_chain(chain):
    """Redesigned eine Agenten-Chain als Graphen mit begrenzten Retries."""
    nodes = chain.get("nodes", [])
    edges = chain.get("edges", [])
    model = chain.get("model", "")
    fallback = chain.get("fallback", "")

    # Extrahiert eindeutige Knoten mit ihren Modellen
    graph = {"nodes": [], "edges": [], "model": model, "fallback": fallback}

    # Fügt eindeutige Knoten hinzu
    seen_models = set()
    for node in nodes:
        m = node.get("model", "")
        if m and m not in seen_models:
            seen_models.add(m)
            graph["nodes"].append(
                {
                    "id": node.get("id", node.get("name", m)),
                    "model": m,
                    "type": node.get("type", "model"),
                    "free": m.endswith("-free") or m in {"antigravity/gemini-*"},
                }
            )

    # Fügt Fallback- und Retry-Limit-Edges hinzu
    for edge in edges:
        src = edge.get("source", "")
        tgt = edge.get("target", "")
        label = edge.get("label", "")

        # Fügt einen Fallback-Edge vom Hauptmodell zum Backup hinzu
        if label == "fallback" or (src and tgt and src != tgt):
            if tgt not in [n.get("id", "") for n in graph["nodes"]]:
                graph["nodes"].append(
                    {
                        "id": tgt,
                        "model": tgt,
                        "type": "model",
                        "free": tgt.endswith("-free") or tgt in {"antigravity/gemini-*"},
                    }
                )
            graph["edges"].append(
                {"source": src, "target": tgt, "label": "retry_limitata" if "retry" in label.lower() else "fallback"}
            )

    # Wenn keine expliziten Edges existieren, fügt einen impliziten Fallback hinzu
    if not graph["edges"] and len(graph["nodes"]) > 1:
        graph["edges"].append(
            {"source": graph["nodes"][0]["id"], "target": graph["nodes"][-1]["id"], "label": "fallback"}
        )

    return graph


def main():
    """Führt das Redesign der Agenten-Chains als Graphen aus."""
    print("=== LangGraph: Redesign von Agenten-Chains als Graphen ===")
    print(f"Laufdatum: {RUN_DATE}")
    print()

    chains = load_agent_chains()
    print(f"{len(chains)} Agenten-Chains geladen")

    redesigned = []
    for i, chain in enumerate(chains):
        graph = redesign_chain(chain)
        redesigned.append(graph)

        print(f"Chain {i + 1}: {chain.get('name', 'unnamed')}")
        print(f"  Hauptmodell: {graph['model']}")
        print(f"  Knoten: {', '.join(n['model'] for n in graph['nodes'])}")
        print(f"  Edges: {len(graph['edges'])}")
        for edge in graph["edges"][:3]:  # Zeigt die ersten 3 Edges
            print(f"    - {edge['source']} ->{edge['label']}-> {edge['target']}")
        if len(graph["edges"]) > 3:
            print(f"    ... und weitere {len(graph['edges']) - 3} Edges")
        print()

    # Ergebnis speichern
    output_path = os.path.join(AGENT_DIR, f".last-langgraph-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Chains analyzed: {len(chains)}\n")
        f.write(f"Redesigned graphs: {len(redesigned)}\n")
        f.writelines(f"- {g['model']}: {len(g['nodes'])} nodes, {len(g['edges'])} edges\n" for g in redesigned)

    print(f"Ergebnis gespeichert in: {output_path}")
    print()
    print("Nächster Schritt: die Graphen prüfen und die neuen Free-Tier-Modelle anwenden.")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: langgraph/chain-redesign.py [-h]")
        print("usage: langgraph/chain-redesign.py [-h]")
        raise SystemExit(0)
    main()
