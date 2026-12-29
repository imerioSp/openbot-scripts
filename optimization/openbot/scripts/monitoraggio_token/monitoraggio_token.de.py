#!/usr/bin/env python3
"""Skript zur täglichen Überwachung des Token-Verbrauchs.

Führt die Token-Zusammenfassung des Vortags aus (Run nach Mitternacht)
und speichert eine kurze Zusammenfassung auf Mem0. Ausgabe: 2-3 wesentliche Zeilen für Telegram.

Verwendung:
    python monitoraggio_token.py
    # oder via routine: openbot.run_routine monitoraggio-consumi-token-giornaliero
"""

import os
import sqlite3
import sys
from datetime import datetime, timedelta

# Pfade (OpenBot local working dir)
AGENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR", "/data/OpenBot/Shared")
DB_PATH = os.path.join(SHARED_DIR, "openbot.db")
# MEM0_DB_PATH = os.path.join(SHARED_DIR, "mem0.db")  # optional

# Run nach Mitternacht: ieri = Vortag relativ zum Run-Datum
# Run nach Mitternacht: gestern; sonst heute (wenn das 00:25-Fenster schon vorbei ist)
now = datetime.now()
if now.hour >= 1:  # nach 01:00 Uhr ist gestern vollständig
    RUN_DATE = (now - timedelta(days=1)).strftime("%Y-%m-%d")
else:  # vor 01:00 Uhr, heute (Daten noch nicht geschrieben)
    RUN_DATE = now.strftime("%Y-%m-%d")


def main():
    # Prüfen, ob heute bereits gelaufen
    # (einfache Prüfung: wenn die .last-run-Datei existiert und das heutige Datum enthält, überspringen)
    last_run_marker = os.path.join(AGENT_DIR, ".last-token-run")
    if os.path.exists(last_run_marker):
        with open(last_run_marker, "r") as f:
            last_date = f.read().strip()
        if last_date == RUN_DATE:
            print("✅ Heute bereits ausgeführt. Nicht wiederholen.")
            return

    # Lesen aus openbot.db
    totals = {"input": 0, "output": 0, "bots": {}, "modelli": {}}
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        # Abfrage: Zeitraum 00:00-24:00 von gestern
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
    except Exception as e:  # noqa: BLE001 - eine fehlende oder unlesbare DB darf die Zusammenfassung nicht stoppen
        rows = []
        print(f"⚠️ DB-Lesefehler: {e}")

    # Aggregation
    total_input = 0
    total_output = 0
    for row in rows:
        bot, modello, inp, out = row
        total_input += inp or 0
        total_output += out or 0
        totals["bots"][bot] = totals["bots"].get(bot, 0) + (inp or 0) + (out or 0)
        totals["modelli"][modello] = totals["modelli"].get(modello, 0) + (inp or 0) + (out or 0)

    # Geschätzte Kosten (free-tier: $0.00; sonst Preistabelle)
    costo_usd = 0.0
    costo_eur = 0.0  # vereinfacht: free-tier

    # Ausgabe 2-3 Zeilen
    lines = [
        f"Tokens gesamt: ~{total_input + total_output} (input: {total_input}, output: {total_output})",
        f"Kosten: ${costo_usd:.2f} EUR {costo_eur:.2f}",
        f"Tag: {RUN_DATE}",
    ]

    for line in lines:
        print(line)

    # Speichern auf Mem0 (vereinfacht: nur ausgeben, echte Implementierung nutzt openbot.remember)
    print("\n--- Mem0 save (Konzept) ---")
    print(
        f'add_memory({{"text": "Token-Zusammenfassung {RUN_DATE}: {total_input + total_output} Tokens, Kosten ${costo_usd:.2f}", "user_id": "utente", "agent_id": "OptimizerBot", "app_id": "openbot"}})'
    )
    print("--- Ende Mem0 save ---")

    # Run-Datum markieren
    with open(last_run_marker, "w") as f:
        f.write(RUN_DATE)


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: monitoraggio_token/monitoraggio_token.py [-h]")
        print("usage: monitoraggio_token/monitoraggio_token.py [-h]")
        raise SystemExit(0)
    main()
