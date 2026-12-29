#!/usr/bin/env python3
"""openclaw script: routing of chat message intents.

Routes incoming messages to the bot based on the detected intent,
redirecting to the appropriate handler and reducing wrong API calls
(and the related token consumption).

Usage:
    python openclaw.py
    # or via routine: openbot.run_routine openclaw-route-messages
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
    """Detects the intent of a message based on keywords."""
    msg_lower = message.lower()
    scores: dict[str, int] = defaultdict(int)

    for intent, keywords in INTENT_KEYWORDS.items():
        if intent == "default":
            continue
        for kw in keywords:
            if kw in msg_lower:
                scores[intent] += 1

    # If no intent matches, return default
    if not scores:
        return "default"

    # Otherwise return the intent with the highest score
    best_intent = max(scores, key=lambda intent: scores[intent])
    return best_intent


def route_message(message: str, handlers: dict | None = None) -> str:
    """Routes a message to the appropriate handler."""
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
    """Run example message routing."""
    print("=== OpenClaw: chat message intent routing ===")
    print(f"Run date: {RUN_DATE}")
    print()

    # Example: typical messages the bots receive
    sample_messages = [
        "Can I have a report on the tokens consumed yesterday?",
        "I need to triage Jira issue IME-123 in To Do status",
        "Optimize this prompt to save tokens",
        "Run QA tests on the login site",
        "Publish a post on LinkedIn for the new release",
        "What is the estimated cost of the Claude model this month?",
    ]

    # Define available handlers (names, not real functions)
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
        print(f"Message: {msg}")
        print(f"Routing: {routed}")
        print()
        triaged += 1

    # Save result
    output_path = os.path.join(AGENT_DIR, f".last-openclaw-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Messages triaged: {triaged}\n")
        f.write(f"Available handlers: {', '.join(available_handlers.keys())}\n")

    print(f"Result saved in: {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: openclaw/openclaw.py [-h]")
        print("usage: openclaw/openclaw.py [-h]")
        raise SystemExit(0)
    main()
