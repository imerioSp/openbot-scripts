#!/usr/bin/env python3
"""Script openclaw: roteamento de intenções de mensagens de chat.

Roteia as mensagens recebidas para o bot com base na intenção detectada,
redirecionando para o handler apropriado e reduzindo as chamadas de API
erradas (e o consumo de tokens associado).

Uso:
    python openclaw.py
    # ou via routine: openbot.run_routine openclaw-route-messages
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
    """Detecta a intenção de uma mensagem com base nas palavras-chave."""
    msg_lower = message.lower()
    scores: dict[str, int] = defaultdict(int)

    for intent, keywords in INTENT_KEYWORDS.items():
        if intent == "default":
            continue
        for kw in keywords:
            if kw in msg_lower:
                scores[intent] += 1

    # Se nenhuma intent corresponde, retornar default
    if not scores:
        return "default"

    # Caso contrário, retornar a intent com a pontuação mais alta
    best_intent = max(scores, key=lambda intent: scores[intent])
    return best_intent


def route_message(message: str, handlers: dict | None = None) -> str:
    """Roteia uma mensagem para o handler apropriado."""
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
    """Executar o roteamento de exemplo de mensagens."""
    print("=== OpenClaw: roteamento de intenções de mensagens de chat ===")
    print(f"Data da run: {RUN_DATE}")
    print()

    # Exemplo: mensagens típicas que os bots recebem
    sample_messages = [
        "Posso ter um relatório sobre os tokens consumidos ontem?",
        "Preciso triar a issue Jira IME-123 em status To Do",
        "Otimize este prompt para economizar tokens",
        "Execute testes QA no site de login",
        "Publique um post no LinkedIn para o novo lançamento",
        "Qual é o custo estimado do modelo Claude este mês?",
    ]

    # Definir handlers disponíveis (nomes, não funções reais)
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
        print(f"Mensagem: {msg}")
        print(f"Routing: {routed}")
        print()
        triaged += 1

    # Save result
    output_path = os.path.join(AGENT_DIR, f".last-openclaw-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Messages triaged: {triaged}\n")
        f.write(f"Available handlers: {', '.join(available_handlers.keys())}\n")

    print(f"Resultado salvo em: {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: openclaw/openclaw.py [-h]")
        print("usage: openclaw/openclaw.py [-h]")
        raise SystemExit(0)
    main()
