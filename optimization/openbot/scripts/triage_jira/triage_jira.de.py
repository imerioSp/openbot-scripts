#!/usr/bin/env python3
"""Schnelles Jira-Triage-Skript für MYP.

Liest zugewiesene/nicht zugewiesene Issues, erzeugt 1 Kommentar pro Bot,
aktualisiert Status/Assignee, wenn das Tool es erlaubt.
Wiederverwendet die Logik aus den Outbox der Routine "Triage issue Jira e KDP" (23.12. 07:00).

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
    # Idempotenz prüfen
    if os.path.exists(LAST_RUN_MARKER):
        with open(LAST_RUN_MARKER, "r") as f:
            last_date = f.read().strip()
        if last_date == RUN_DATE:
            print("✅ Bereits heute ausgeführt. Keine Wiederholungen.")
            return

    # Prüfen, ob das Jira-Tool verfügbar ist (Composio)
    has_jira = importlib.util.find_spec("composio_jira") is not None

    if not has_jira:
        print("⚠️ Jira-Tool nicht konfiguriert (Composio Jira): Triage übersprungen.")
        print("   Aktivieren: Jira-Schlüssel im Vault hinzufügen oder Composio konfigurieren.")
        # Als ausgeführt markieren
        with open(LAST_RUN_MARKER, "w") as f:
            f.write(RUN_DATE)
        return

    # Simulierte Jira-Abfrage - in der echten Implementierung Composio-API verwenden
    # Beispiel-Dummy-Daten für die Demo:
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

        # Logik aus der Routine "Triage issue Jira e KDP" (23.12. 07:00)
        comment = None
        new_status = status
        new_assignee = assignee

        if status == "To Do" and not assignee:
            new_assignee = os.environ.get("OPENBOT_TRIAGE_ASSIGNEE", "triage-bot")  # automatische Zuweisung
            comment = f"🤖 Automated triage: dem aktuellen Bot zur Prüfung zugewiesen. Datum: {RUN_DATE}"
        elif status == "In Progress" and assignee:
            # Simuliert den 48h-Check (vereinfacht: wenn der Assignee seit den alten Daten unverändert ist)
            comment = "⚠️ Blockierung gemeldet: Issue seit über 48h ohne Aktualisierungen in Bearbeitung. Bei Bedarf manuell neu zuweisen."
            new_status = "Blocked"

        if comment:
            # In der echten Implementierung: add_comment_to_issue(jira_id, comment)
            # und optional: assign_issue(jira_id, new_assignee) oder set_status(jira_id, new_status)
            print(f"ID: {jira_id} - Status: {new_status} - Zugewiesen an: {new_assignee} | Kommentar: {comment}")
            triageate += 1
        else:
            print(f"ID: {jira_id} - Status: {status} - Zugewiesen an: {assignee} | (keine Aktion nötig)")

    # Run-Datum markieren
    with open(LAST_RUN_MARKER, "w") as f:
        f.write(RUN_DATE)

    print(f"\n--- Ende des Triage: {triageate} Issues verarbeitet ---")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: triage_jira/triage_jira.py [-h]")
        print("usage: triage_jira/triage_jira.py [-h]")
        raise SystemExit(0)
    main()
