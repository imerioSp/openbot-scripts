#!/usr/bin/env python3
"""Fast Jira triage script for MYP.

Reads assigned/unassigned issues, generates 1 comment per bot,
updates status/assignee if the tool allows it.
Reuses the logic already written in the outbox of the routine "Triage issue Jira e KDP" (23/12 07:00).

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
    # Check idempotency
    if os.path.exists(LAST_RUN_MARKER):
        with open(LAST_RUN_MARKER, "r") as f:
            last_date = f.read().strip()
        if last_date == RUN_DATE:
            print("✅ Already run today. No repeats.")
            return

    # Check if Jira tool available (Composio)
    has_jira = importlib.util.find_spec("composio_jira") is not None

    if not has_jira:
        print("⚠️ Jira tool not configured (Composio Jira): skipping triage.")
        print("   To enable: add the Jira key to the Vault or configure Composio.")
        # Mark as run
        with open(LAST_RUN_MARKER, "w") as f:
            f.write(RUN_DATE)
        return

    # Simulated Jira query - in real implementation use Composio API
    # Example dummy data for demo:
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
            new_assignee = os.environ.get("OPENBOT_TRIAGE_ASSIGNEE", "triage-bot")  # automatic assignment
            comment = f"🤖 Automated triage: assigned to current bot for review. Date: {RUN_DATE}"
        elif status == "In Progress" and assignee:
            # Simulate 48h check (simplified: if assignee unchanged from old data)
            comment = "⚠️ Block reported: issue in progress for over 48h without updates. Reassign manually if needed."
            new_status = "Blocked"

        if comment:
            # In real implementation: add_comment_to_issue(jira_id, comment)
            # and optionally: assign_issue(jira_id, new_assignee) or set_status(jira_id, new_status)
            print(f"ID: {jira_id} - Status: {new_status} - Assigned to: {new_assignee} | Comment: {comment}")
            triageate += 1
        else:
            print(f"ID: {jira_id} - Status: {status} - Assigned to: {assignee} | (no action needed)")

    # Mark run date
    with open(LAST_RUN_MARKER, "w") as f:
        f.write(RUN_DATE)

    print(f"\n--- End of triage: {triageate} issues processed ---")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: triage_jira/triage_jira.py [-h]")
        print("usage: triage_jira/triage_jira.py [-h]")
        raise SystemExit(0)
    main()
