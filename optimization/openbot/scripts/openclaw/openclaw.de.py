#!/usr/bin/env python3
"""openclaw-Skript: Intent-Routing von Chat-Nachrichten.

Routet eingehende Nachrichten zum Bot anhand der erkannten Intention,
leitet sie an den appropriate Handler weiter und reduziert falsche
API-Aufrufe (und den damit verbundenen Token-Verbrauch).

Verwendung:
    python openclaw.py
    # oder via routine: openbot.run_routine openclaw-route-messages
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
    """Erkennt die Intention einer Nachricht anhand der Schlüsselwörter."""
    msg_lower = message.lower()
    scores: dict[str, int] = defaultdict(int)

    for intent, keywords in INTENT_KEYWORDS.items():
        if intent == "default":
            continue
        for kw in keywords:
            if kw in msg_lower:
                scores[intent] += 1

    # Wenn keine intent passt, default zurückgeben
    if not scores:
        return "default"

    # Sonst die intent mit der höchsten Punktzahl zurückgeben
    best_intent = max(scores, key=lambda intent: scores[intent])
    return best_intent


def route_message(message: str, handlers: dict | None = None) -> str:
    """Routet eine Nachricht an den appropriate Handler."""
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
    """Beispiel-Nachrichten-Routing ausführen."""
    print("=== OpenClaw: Intent-Routing von Chat-Nachrichten ===")
    print(f"Run-Datum: {RUN_DATE}")
    print()

    # Beispiel: typische Nachrichten, die die Bots erhalten
    sample_messages = [
        "Kann ich einen Bericht über die gestern verbrauchten Tokens bekommen?",
        "Ich muss die Jira-Issue IME-123 im Status To Do triagen",
        "Optimiere diesen Prompt, um Tokens zu sparen",
        "Führe QA-Tests auf der Login-Seite aus",
        "Veröffentliche einen Post auf LinkedIn für das neue Release",
        "Wie hoch sind die geschätzten Kosten des Claude-Modells diesen Monat?",
    ]

    # Verfügbare handlers definieren (Namen, keine echten Funktionen)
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
        print(f"Nachricht: {msg}")
        print(f"Routing: {routed}")
        print()
        triaged += 1

    # Save result
    output_path = os.path.join(AGENT_DIR, f".last-openclaw-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Messages triaged: {triaged}\n")
        f.write(f"Available handlers: {', '.join(available_handlers.keys())}\n")

    print(f"Ergebnis gespeichert in: {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: openclaw/openclaw.py [-h]")
        print("usage: openclaw/openclaw.py [-h]")
        raise SystemExit(0)
    main()
