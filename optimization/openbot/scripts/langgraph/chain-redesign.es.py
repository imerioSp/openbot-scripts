#!/usr/bin/env python3
"""Script langgraph: rediseño de cadenas de agentes como grafos con reintentos limitados.

Reorganiza las cadenas de modelos de los agentes como grafos orientados acíclicos
(DAG) con reintentos limitados, reduciendo llamadas API redundantes y consumo de tokens.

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
    """Carga las cadenas de agentes desde los archivos de configuración."""
    chains = []
    backup_dir = os.path.join(AGENT_DIR, "backup-agents-2026-12-19.json")
    if os.path.exists(backup_dir):
        with open(backup_dir, "r") as f:
            data = json.load(f)
            chains = data.get("chains", [])
    return chains


def redesign_chain(chain):
    """Rediseña una cadena de agentes como grafo con reintentos limitados."""
    nodes = chain.get("nodes", [])
    edges = chain.get("edges", [])
    model = chain.get("model", "")
    fallback = chain.get("fallback", "")

    # Extrae nodos únicos con sus modelos
    graph = {"nodes": [], "edges": [], "model": model, "fallback": fallback}

    # Añade nodos únicos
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

    # Añade aristas de fallback y de reintento limitado
    for edge in edges:
        src = edge.get("source", "")
        tgt = edge.get("target", "")
        label = edge.get("label", "")

        # Añade arista de fallback del modelo principal al backup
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

    # Si no hay aristas explícitas, añade un fallback implícito
    if not graph["edges"] and len(graph["nodes"]) > 1:
        graph["edges"].append(
            {"source": graph["nodes"][0]["id"], "target": graph["nodes"][-1]["id"], "label": "fallback"}
        )

    return graph


def main():
    """Ejecuta el rediseño de cadenas de agentes como grafos."""
    print("=== LangGraph: rediseño de cadenas de agentes como grafos ===")
    print(f"Fecha de ejecución: {RUN_DATE}")
    print()

    chains = load_agent_chains()
    print(f"Cargadas {len(chains)} cadenas de agentes")

    redesigned = []
    for i, chain in enumerate(chains):
        graph = redesign_chain(chain)
        redesigned.append(graph)

        print(f"Cadena {i + 1}: {chain.get('name', 'unnamed')}")
        print(f"  Modelo principal: {graph['model']}")
        print(f"  Nodos: {', '.join(n['model'] for n in graph['nodes'])}")
        print(f"  Aristas: {len(graph['edges'])}")
        for edge in graph["edges"][:3]:  # Muestra las 3 primeras aristas
            print(f"    - {edge['source']} ->{edge['label']}-> {edge['target']}")
        if len(graph["edges"]) > 3:
            print(f"    ... y otras {len(graph['edges']) - 3} aristas")
        print()

    # Guardar resultado
    output_path = os.path.join(AGENT_DIR, f".last-langgraph-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Chains analyzed: {len(chains)}\n")
        f.write(f"Redesigned graphs: {len(redesigned)}\n")
        f.writelines(f"- {g['model']}: {len(g['nodes'])} nodes, {len(g['edges'])} edges\n" for g in redesigned)

    print(f"Resultado guardado en: {output_path}")
    print()
    print("Siguiente paso: revisar los grafos y aplicar los nuevos modelos free-tier.")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: langgraph/chain-redesign.py [-h]")
        print("usage: langgraph/chain-redesign.py [-h]")
        raise SystemExit(0)
    main()
