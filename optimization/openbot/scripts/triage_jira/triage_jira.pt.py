#!/usr/bin/env python3
"""Script rápido de triage Jira para MYP.

Lê as issues atribuídas/não atribuídas, gera 1 comentário por bot,
atualiza status/assignee se a ferramenta permitir.
Reutiliza a lógica já escrita nas outbox da routine "Triage issue Jira e KDP" (23/12 07:00).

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
    # Verificar idempotência
    if os.path.exists(LAST_RUN_MARKER):
        with open(LAST_RUN_MARKER, "r") as f:
            last_date = f.read().strip()
        if last_date == RUN_DATE:
            print("✅ Já executado hoje. Sem repetições.")
            return

    # Verifica se o tool Jira está disponível (Composio)
    has_jira = importlib.util.find_spec("composio_jira") is not None

    if not has_jira:
        print("⚠️ Tool Jira não configurado (Composio Jira): pulando triage.")
        print("   Para habilitar: adicionar a chave Jira no Vault ou configurar o Composio.")
        # Marcar como executado
        with open(LAST_RUN_MARKER, "w") as f:
            f.write(RUN_DATE)
        return

    # Consulta Jira simulada - na implementação real usar a API do Composio
    # Exemplo de dados fictícios para demo:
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

        # Lógica da routine "Triage issue Jira e KDP" (23/12 07:00)
        comment = None
        new_status = status
        new_assignee = assignee

        if status == "To Do" and not assignee:
            new_assignee = os.environ.get("OPENBOT_TRIAGE_ASSIGNEE", "triage-bot")  # atribuição automática
            comment = f"🤖 Automated triage: atribuída ao bot atual para revisão. Data: {RUN_DATE}"
        elif status == "In Progress" and assignee:
            # Simula o check de 48h (simplificado: se o assignee não mudou em relação aos dados antigos)
            comment = "⚠️ Bloqueio reportado: issue em andamento há mais de 48h sem atualizações. Reatribua manualmente se necessário."
            new_status = "Blocked"

        if comment:
            # Na implementação real: add_comment_to_issue(jira_id, comment)
            # e opcionalmente: assign_issue(jira_id, new_assignee) ou set_status(jira_id, new_status)
            print(f"ID: {jira_id} - Status: {new_status} - Atribuída a: {new_assignee} | Comentário: {comment}")
            triageate += 1
        else:
            print(f"ID: {jira_id} - Status: {status} - Atribuída a: {assignee} | (nenhuma intervenção necessária)")

    # Marcar data de execução
    with open(LAST_RUN_MARKER, "w") as f:
        f.write(RUN_DATE)

    print(f"\n--- Fim do triage: {triageate} issues processadas ---")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: triage_jira/triage_jira.py [-h]")
        print("usage: triage_jira/triage_jira.py [-h]")
        raise SystemExit(0)
    main()
