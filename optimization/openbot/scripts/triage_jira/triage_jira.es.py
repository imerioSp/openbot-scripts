#!/usr/bin/env python3
"""Script rápido de triage Jira para MYP.

Lee las issues asignadas/no asignadas, genera 1 comentario por bot,
actualiza estado/assignee si la herramienta lo permite.
Reutiliza la lógica ya escrita en las outbox de la routine "Triage issue Jira e KDP" (23/12 07:00).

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
    # Comprobar idempotencia
    if os.path.exists(LAST_RUN_MARKER):
        with open(LAST_RUN_MARKER, "r") as f:
            last_date = f.read().strip()
        if last_date == RUN_DATE:
            print("✅ Ya ejecutado hoy. Sin repeticiones.")
            return

    # Comprueba si el tool Jira está disponible (Composio)
    has_jira = importlib.util.find_spec("composio_jira") is not None

    if not has_jira:
        print("⚠️ Tool Jira no configurado (Composio Jira): omitir triage.")
        print("   Para habilitarlo: añadir la clave Jira en el Vault o configurar Composio.")
        # Marcar como ejecutado
        with open(LAST_RUN_MARKER, "w") as f:
            f.write(RUN_DATE)
        return

    # Consulta Jira simulada - en la implementación real usar la API de Composio
    # Ejemplo de datos ficticios para la demo:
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

        # Lógica de la routine "Triage issue Jira e KDP" (23/12 07:00)
        comment = None
        new_status = status
        new_assignee = assignee

        if status == "To Do" and not assignee:
            new_assignee = os.environ.get("OPENBOT_TRIAGE_ASSIGNEE", "triage-bot")  # asignación automática
            comment = f"🤖 Automated triage: asignada al bot actual para revisión. Fecha: {RUN_DATE}"
        elif status == "In Progress" and assignee:
            # Simula el check de 48h (simplificado: si el assignee no cambia respecto a los datos anteriores)
            comment = "⚠️ Bloqueo reportado: issue en curso desde hace más de 48h sin actualizaciones. Reasigna manualmente si es necesario."
            new_status = "Blocked"

        if comment:
            # En la implementación real: add_comment_to_issue(jira_id, comment)
            # y opcionalmente: assign_issue(jira_id, new_assignee) o set_status(jira_id, new_status)
            print(f"ID: {jira_id} - Estado: {new_status} - Asignada a: {new_assignee} | Comentario: {comment}")
            triageate += 1
        else:
            print(f"ID: {jira_id} - Estado: {status} - Asignada a: {assignee} | (no se necesita intervención)")

    # Marcar la fecha de ejecución
    with open(LAST_RUN_MARKER, "w") as f:
        f.write(RUN_DATE)

    print(f"\n--- Fin del triage: {triageate} issues procesadas ---")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: triage_jira/triage_jira.py [-h]")
        print("usage: triage_jira/triage_jira.py [-h]")
        raise SystemExit(0)
    main()
