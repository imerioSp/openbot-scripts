#!/usr/bin/env python3
"""Script langgraph : redesign des chaînes d'agents en graphes avec retries limités.

Réorganise les chaînes de modèles des agents sous forme de graphes orientés acycliques
(DAG) avec retries limités, réduisant les appels API redondants et la consommation de tokens.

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
    """Charge les chaînes d'agents depuis les fichiers de configuration."""
    chains = []
    backup_dir = os.path.join(AGENT_DIR, "backup-agents-2026-12-19.json")
    if os.path.exists(backup_dir):
        with open(backup_dir, "r") as f:
            data = json.load(f)
            chains = data.get("chains", [])
    return chains


def redesign_chain(chain):
    """Redésigne une chaîne d'agents en graphe avec retries limités."""
    nodes = chain.get("nodes", [])
    edges = chain.get("edges", [])
    model = chain.get("model", "")
    fallback = chain.get("fallback", "")

    # Extrait les nœuds uniques avec leurs modèles
    graph = {"nodes": [], "edges": [], "model": model, "fallback": fallback}

    # Ajoute les nœuds uniques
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

    # Ajoute les arêtes de fallback et de retry limité
    for edge in edges:
        src = edge.get("source", "")
        tgt = edge.get("target", "")
        label = edge.get("label", "")

        # Ajoute une arête de fallback du modèle principal au backup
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

    # S'il n'y a pas d'arêtes explicites, ajoute un fallback implicite
    if not graph["edges"] and len(graph["nodes"]) > 1:
        graph["edges"].append(
            {"source": graph["nodes"][0]["id"], "target": graph["nodes"][-1]["id"], "label": "fallback"}
        )

    return graph


def main():
    """Exécute le redesign des chaînes d'agents en graphes."""
    print("=== LangGraph : redesign des chaînes d'agents en graphes ===")
    print(f"Date d'exécution : {RUN_DATE}")
    print()

    chains = load_agent_chains()
    print(f"{len(chains)} chaînes d'agents chargées")

    redesigned = []
    for i, chain in enumerate(chains):
        graph = redesign_chain(chain)
        redesigned.append(graph)

        print(f"Chaîne {i + 1} : {chain.get('name', 'unnamed')}")
        print(f"  Modèle principal : {graph['model']}")
        print(f"  Nœuds : {', '.join(n['model'] for n in graph['nodes'])}")
        print(f"  Arêtes : {len(graph['edges'])}")
        for edge in graph["edges"][:3]:  # Affiche les 3 premières arêtes
            print(f"    - {edge['source']} ->{edge['label']}-> {edge['target']}")
        if len(graph["edges"]) > 3:
            print(f"    ... et {len(graph['edges']) - 3} autres arêtes")
        print()

    # Enregistrer le résultat
    output_path = os.path.join(AGENT_DIR, f".last-langgraph-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Chains analyzed: {len(chains)}\n")
        f.write(f"Redesigned graphs: {len(redesigned)}\n")
        f.writelines(f"- {g['model']}: {len(g['nodes'])} nodes, {len(g['edges'])} edges\n" for g in redesigned)

    print(f"Résultat enregistré dans : {output_path}")
    print()
    print("Prochaine étape : réviser les graphes et appliquer les nouveaux modèles free-tier.")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: langgraph/chain-redesign.py [-h]")
        print("usage: langgraph/chain-redesign.py [-h]")
        raise SystemExit(0)
    main()
