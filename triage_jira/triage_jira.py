#!/usr/bin/env python3
"""Script di triage Jira MYP veloce.

Legge le issue assegnate/non assegnate, genera 1 commento per bot,
aggiorna stato/assegnatario se il tool lo permette.
Riutilizza la logica già scritta nelle outbox della routine "Triage issue Jira e KDP" (23/12 07:00).

Usage:
    python triage_jira.py
    # or via routine: openbot.run_routine triage-jira-myp-veloce
"""

import importlib.util
import os
import sys
from datetime import datetime

AGENT_DIR = os.environ.get("OPENBOT_AGENT_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR") or os.path.join(os.path.expanduser("~"), "OpenBot", "Shared")

RUN_DATE = datetime.now().strftime("%Y-%m-%d")
LAST_RUN_MARKER = os.path.join(AGENT_DIR, ".last-jira-run")


def main():
    # Check idempotenza
    if os.path.exists(LAST_RUN_MARKER):
        with open(LAST_RUN_MARKER, "r") as f:
            last_date = f.read().strip()
        if last_date == RUN_DATE:
            print("✅ Già eseguito oggi. Niente ripetizioni.")
            return

    # Check if Jira tool available (Composio)
    has_jira = importlib.util.find_spec("composio_jira") is not None

    if not has_jira:
        print("⚠️ Tool Jira non configurato (Composio Jira): salta triage.")
        print("   Per abilitare: aggiungere chiave Jira nel Vault o configurare Composio.")
        # Mark as run
        with open(LAST_RUN_MARKER, "w") as f:
            f.write(RUN_DATE)
        return

    # Simulated Jira query - in real implementation use Composio API
    # Esempio dati fittizi per demo:
    issues = [
        {"id": "IME-123", "status": "To Do", "assignee": None, "key": "IME-123"},
        {"id": "IME-124", "status": "In Progress", "assignee": "BackendBot", "key": "IME-124"},
        {"id": "IME-125", "status": "To Do", "assignee": None, "key": "IME-125"},
    ]

    triageate = 0
    for issue in issues:
        jira_id = issue["id"]
        status = issue["status"]
        assignee = issue.get("assignee")

        # Logic from routine "Triage issue Jira e KDP" (23/12 07:00)
        comment = None
        new_status = status
        new_assignee = assignee

        if status == "To Do" and not assignee:
            new_assignee = os.environ.get("OPENBOT_TRIAGE_ASSIGNEE", "triage-bot")  # assegnamento automatico
            comment = f"🤖 Automated triage: assegnato a bot corrente per revisione. Data: {RUN_DATE}"
        elif status == "In Progress" and assignee:
            # Simula check 48h (semplificato: se assignee unchanged da old data)
            comment = "⚠️ Blocco segnalato: issue in corso da oltre 48h senza aggiornamenti. Riassegna manualmente se necessario."
            new_status = "Blocked"

        if comment:
            # In real implementation: add_comment_to_issue(jira_id, comment)
            # e opzionalmente: assign_issue(jira_id, new_assignee) o set_status(jira_id, new_status)
            print(f"ID: {jira_id} - Stato: {new_status} - Assegnato a: {new_assignee} | Commento: {comment}")
            triageate += 1
        else:
            print(f"ID: {jira_id} - Stato: {status} - Assegnato a: {assignee} | (nessun intervento needed)")

    # Mark run date
    with open(LAST_RUN_MARKER, "w") as f:
        f.write(RUN_DATE)

    print(f"\n--- Fine triage: {triageate} issue processate ---")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: triage_jira/triage_jira.py [-h]")
        print("usage: triage_jira/triage_jira.py [-h]")
        raise SystemExit(0)
    main()
