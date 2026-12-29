#!/usr/bin/env python3
"""openclaw script: routage des intents de messages de chat.

Route les messages entrants vers le bot en fonction de l'intent détecté,
en redirigeant vers le handler approprié et en réduisant les appels API
erronés (et la consommation de tokens associée).

Usage :
    python openclaw.py
    # ou via routine : openbot.run_routine openclaw-route-messages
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
    """Détecte l'intent d'un message à partir des mots-clés."""
    msg_lower = message.lower()
    scores: dict[str, int] = defaultdict(int)

    for intent, keywords in INTENT_KEYWORDS.items():
        if intent == "default":
            continue
        for kw in keywords:
            if kw in msg_lower:
                scores[intent] += 1

    # Si aucun intent ne correspond, renvoyer default
    if not scores:
        return "default"

    # Sinon renvoyer l'intent avec le score le plus élevé
    best_intent = max(scores, key=lambda intent: scores[intent])
    return best_intent


def route_message(message: str, handlers: dict | None = None) -> str:
    """Route un message vers le handler approprié."""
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
    """Exécuter le routing d'exemple de messages."""
    print("=== OpenClaw : routage des intents de messages de chat ===")
    print(f"Date de run : {RUN_DATE}")
    print()

    # Exemple : messages typiques que les bots reçoivent
    sample_messages = [
        "Puis-je avoir un rapport sur les tokens consommés hier ?",
        "Je dois trier l'issue Jira IME-123 en statut To Do",
        "Optimise ce prompt pour économiser des tokens",
        "Exécute des tests QA sur le site de connexion",
        "Publie un post sur LinkedIn pour la nouvelle version",
        "Quel est le coût estimé du modèle Claude ce mois-ci ?",
    ]

    # Définir les handlers disponibles (noms, pas de vraies fonctions)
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
        print(f"Message : {msg}")
        print(f"Routing : {routed}")
        print()
        triaged += 1

    # Save result
    output_path = os.path.join(AGENT_DIR, f".last-openclaw-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Messages triaged: {triaged}\n")
        f.write(f"Available handlers: {', '.join(available_handlers.keys())}\n")

    print(f"Résultat enregistré dans : {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: openclaw/openclaw.py [-h]")
        print("usage: openclaw/openclaw.py [-h]")
        raise SystemExit(0)
    main()
