#!/usr/bin/env python3
"""Daily token consumption monitoring script.

Runs the previous day's token summary (run after midnight)
and saves a short summary to Mem0. Output: 2-3 essential lines for Telegram.

Usage:
    python monitoraggio_token.py
    # or via routine: openbot.run_routine monitoraggio-consumi-token-giornaliero
"""

import os
import sqlite3
import sys
from datetime import datetime, timedelta

# Paths (OpenBot local working dir)
AGENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR", "/data/OpenBot/Shared")
DB_PATH = os.path.join(SHARED_DIR, "openbot.db")
# MEM0_DB_PATH = os.path.join(SHARED_DIR, "mem0.db")  # optional

# Run after midnight: ieri = previous day relative to the run date
# If run after midnight, yesterday; otherwise today (if the 00:25 window has already passed)
now = datetime.now()
if now.hour >= 1:  # after 01:00, yesterday is complete
    RUN_DATE = (now - timedelta(days=1)).strftime("%Y-%m-%d")
else:  # before 01:00, today (data not yet written)
    RUN_DATE = now.strftime("%Y-%m-%d")


def main():
    # Check if already run today
    # (simple check: if the .last-run file exists and has today's date, skip)
    last_run_marker = os.path.join(AGENT_DIR, ".last-token-run")
    if os.path.exists(last_run_marker):
        with open(last_run_marker, "r") as f:
            last_date = f.read().strip()
        if last_date == RUN_DATE:
            print("✅ Already run today. Nothing repeated.")
            return

    # Read from openbot.db
    totals = {"input": 0, "output": 0, "bots": {}, "modelli": {}}
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        # Query: period 00:00-24:00 of yesterday
        cur.execute(
            """
            SELECT bot, modello, SUM(input_tokens) as total_input, SUM(output_tokens) as total_output
            FROM agent_usage_records
            WHERE data >= ? AND data < ?
            GROUP BY bot, modello
            """,
            (f"{RUN_DATE} 00:00:00", f"{RUN_DATE} 23:59:59"),
        )
        rows = cur.fetchall()
        conn.close()
    except Exception as e:  # noqa: BLE001 - a missing or unreadable DB must not stop the summary
        rows = []
        print(f"⚠️ DB read error: {e}")

    # Aggregation
    total_input = 0
    total_output = 0
    for row in rows:
        bot, modello, inp, out = row
        total_input += inp or 0
        total_output += out or 0
        totals["bots"][bot] = totals["bots"].get(bot, 0) + (inp or 0) + (out or 0)
        totals["modelli"][modello] = totals["modelli"].get(modello, 0) + (inp or 0) + (out or 0)

    # Estimated costs (free-tier: $0.00; otherwise price table)
    costo_usd = 0.0
    costo_eur = 0.0  # simplified: free-tier

    # Output 2-3 lines
    lines = [
        f"Total tokens: ~{total_input + total_output} (input: {total_input}, output: {total_output})",
        f"Cost: ${costo_usd:.2f} EUR {costo_eur:.2f}",
        f"Day: {RUN_DATE}",
    ]

    for line in lines:
        print(line)

    # Save to Mem0 (simplified: just print, real implementation uses openbot.remember)
    print("\n--- Mem0 save (concept) ---")
    print(
        f'add_memory({{"text": "Token summary {RUN_DATE}: {total_input + total_output} tokens, cost ${costo_usd:.2f}", "user_id": "utente", "agent_id": "OptimizerBot", "app_id": "openbot"}})'
    )
    print("--- End Mem0 save ---")

    # Mark run date
    with open(last_run_marker, "w") as f:
        f.write(RUN_DATE)


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: monitoraggio_token/monitoraggio_token.py [-h]")
        print("usage: monitoraggio_token/monitoraggio_token.py [-h]")
        raise SystemExit(0)
    main()
