#!/usr/bin/env python3
"""Script openclaw: enrutamiento de intenciones de mensajes de chat.

Enruta los mensajes entrantes al bot según la intención detectada,
derivando al handler apropiado y reduciendo las llamadas API
equivocadas (y el consumo de tokens asociado).

Uso:
    python openclaw.py
    # o vía routine: openbot.run_routine openclaw-route-messages
"""

import json
import os
import sys
from collections import defaultdict
from datetime import datetime

AGENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR", "/data/OpenBot/Shared")

RUN_DATE = datetime.now().strftime("%Y-%m-%d")

# Intent categories and their keyword mappings
INTENT_KEYWORDS = {
    "token_analysis": [
        "token",
        "consumo",
        "costo",
        "spreco",
        "report",
        "monitoraggio",
        "usage",
        "credito",
        "free",
        "modello",
    ],
    "triage_jira": ["jira", "issue", "bug", "task", "assegnatario", "stato", "workflow", "composio"],
    "prompt_optimization": ["prompt", "ottimizza", "token", "riduci", "compresso", "smolagents", "pydantic"],
    "qa_test": ["test", "qa", "pass", "fail", "screenshot", "automazione", "verifica"],
    "social_post": ["post", "social", "pubblica", "instagram", "facebook", "linkedin", "twitter"],
    "default": [],
}


def detect_intent(message: str) -> str:
    """Detecta la intención de un mensaje basándose en las palabras clave."""
    msg_lower = message.lower()
    scores: dict[str, int] = defaultdict(int)

    for intent, keywords in INTENT_KEYWORDS.items():
        if intent == "default":
            continue
        for kw in keywords:
            if kw in msg_lower:
                scores[intent] += 1

    # Si ninguna intent coincide, devolver default
    if not scores:
        return "default"

    # Si no, devolver la intent con la puntuación más alta
    best_intent = max(scores, key=lambda intent: scores[intent])
    return best_intent


def route_message(message: str, handlers: dict | None = None) -> str:
    """Enruta un mensaje al handler apropiado."""
    intent = detect_intent(message)
    table = handlers or {}
    handler_name = table.get(intent, table.get("default", "general_handler"))

    # Simulated routing - in real implementation, this would call the actual handler
    result = {
        "intent": intent,
        "handler": handler_name,
        "message": message[:80] + "..." if len(message) > 80 else message,
        "action": f"Route to {handler_name} for {intent}",
        "timestamp": RUN_DATE,
    }

    return json.dumps(result, ensure_ascii=False, indent=2)


def main():
    """Ejecutar el enrutamiento de ejemplo de mensajes."""
    print("=== OpenClaw: enrutamiento de intenciones de mensajes de chat ===")
    print(f"Fecha de run: {RUN_DATE}")
    print()

    # Ejemplo: mensajes típicos que reciben los bots
    sample_messages = [
        "¿Puedo tener un informe sobre los tokens consumidos ayer?",
        "Debo triar la issue Jira IME-123 en estado To Do",
        "Optimiza este prompt para ahorrar tokens",
        "Ejecuta pruebas QA en el sitio de inicio de sesión",
        "Publica un post en LinkedIn para el nuevo lanzamiento",
        "¿Cuál es el costo estimado del modelo Claude este mes?",
    ]

    # Definir handlers disponibles (nombres, no funciones reales)
    available_handlers = {
        "token_analysis": "OptimizerBot",
        "triage_jira": "BackendBot",
        "prompt_optimization": "OptimizerBot",
        "qa_test": "MobileQA",
        "social_post": "SocialBot",
        "default": "GeneralHandler",
    }

    triaged = 0
    for msg in sample_messages:
        routed = route_message(msg, available_handlers)
        print(f"Mensaje: {msg}")
        print(f"Routing: {routed}")
        print()
        triaged += 1

    # Save result
    output_path = os.path.join(AGENT_DIR, f".last-openclaw-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Messages triaged: {triaged}\n")
        f.write(f"Available handlers: {', '.join(available_handlers.keys())}\n")

    print(f"Resultado guardado en: {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: openclaw/openclaw.py [-h]")
        print("usage: openclaw/openclaw.py [-h]")
        raise SystemExit(0)
    main()
