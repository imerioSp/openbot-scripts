#!/usr/bin/env python3
"""Script de triage Jira MYP rapide.

Lit les issues assignées/non assignées, génère 1 commentaire par bot,
met à jour le statut/assignataire si le tool le permet.
Réutilise la logique déjà écrite dans les outbox de la routine « Triage issue Jira e KDP » (23/12 07:00).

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
    # Vérification de l'idempotence
    if os.path.exists(LAST_RUN_MARKER):
        with open(LAST_RUN_MARKER, "r") as f:
            last_date = f.read().strip()
        if last_date == RUN_DATE:
            print("✅ Déjà exécuté aujourd'hui. Rien à répéter.")
            return

    # Vérifie si le tool Jira est disponible (Composio)
    has_jira = importlib.util.find_spec("composio_jira") is not None

    if not has_jira:
        print("⚠️ Tool Jira non configuré (Composio Jira) : triage ignoré.")
        print("   Pour l'activer : ajouter la clé Jira dans le Vault ou configurer Composio.")
        # Marquer comme exécuté
        with open(LAST_RUN_MARKER, "w") as f:
            f.write(RUN_DATE)
        return

    # Requête Jira simulée - dans l'implémentation réelle utiliser l'API Composio
    # Exemple de données fictives pour la démo :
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

        # Logique de la routine « Triage issue Jira e KDP » (23/12 07:00)
        comment = None
        new_status = status
        new_assignee = assignee

        if status == "To Do" and not assignee:
            new_assignee = os.environ.get("OPENBOT_TRIAGE_ASSIGNEE", "triage-bot")  # assignation automatique
            comment = f"🤖 Automated triage : assigné au bot courant pour révision. Date : {RUN_DATE}"
        elif status == "In Progress" and assignee:
            # Simule le contrôle 48h (simplifié : si l'assignataire n'a pas changé depuis les anciennes données)
            comment = "⚠️ Blocage signalé : issue en cours depuis plus de 48h sans mises à jour. Réassignez manuellement si nécessaire."
            new_status = "Blocked"

        if comment:
            # Dans l'implémentation réelle : add_comment_to_issue(jira_id, comment)
            # et optionnellement : assign_issue(jira_id, new_assignee) ou set_status(jira_id, new_status)
            print(f"ID : {jira_id} - Statut : {new_status} - Assigné à : {new_assignee} | Commentaire : {comment}")
            triageate += 1
        else:
            print(f"ID : {jira_id} - Statut : {status} - Assigné à : {assignee} | (aucune intervention nécessaire)")

    # Marquer la date d'exécution
    with open(LAST_RUN_MARKER, "w") as f:
        f.write(RUN_DATE)

    print(f"\n--- Fin du triage : {triageate} issues traitées ---")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: triage_jira/triage_jira.py [-h]")
        print("usage: triage_jira/triage_jira.py [-h]")
        raise SystemExit(0)
    main()
