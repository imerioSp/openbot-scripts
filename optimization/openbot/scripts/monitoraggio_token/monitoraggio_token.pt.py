#!/usr/bin/env python3
"""Script de monitoramento di consumo di tokens giornaliero.

Esegue il riepilogo token del giorno precedente (run dopo la mezzanotte)
e salva un breve riepilogo su Mem0. Output: 2-3 righe essenziali per Telegram.

Uso:
    python monitoraggio_token.py
    # oppure via routine: openbot.run_routine monitoraggio-consumi-token-giornaliero
"""

import os
import sqlite3
import sys
from datetime import datetime, timedelta

# Percorsi (OpenBot local working dir)
AGENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR", "/data/OpenBot/Shared")
DB_PATH = os.path.join(SHARED_DIR, "openbot.db")
# MEM0_DB_PATH = os.path.join(SHARED_DIR, "mem0.db")  # opzionale

# Run dopo la mezzanotte: ieri = giorno precedente alla data della run
# Se run dopo la mezzanotte, ieri; altrimenti oggi (se la finestra 00:25 è già passata)
now = datetime.now()
if now.hour >= 1:  # dopo le 01:00, ieri è completo
    RUN_DATE = (now - timedelta(days=1)).strftime("%Y-%m-%d")
else:  # prima delle 01:00, oggi (dati non ancora scritti)
    RUN_DATE = now.strftime("%Y-%m-%d")


def main():
    # Verifica se già eseguito oggi
    # (controllo semplice: se il file .last-run esiste e ha la data odierna, salta)
    last_run_marker = os.path.join(AGENT_DIR, ".last-token-run")
    if os.path.exists(last_run_marker):
        with open(last_run_marker, "r") as f:
            last_date = f.read().strip()
        if last_date == RUN_DATE:
            print("✅ Già eseguito oggi. Niente ripetizioni.")
            return

    # Lettura da openbot.db
    totals = {"input": 0, "output": 0, "bots": {}, "modelli": {}}
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        # Query: periodo 00:00-24:00 di ieri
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
    except Exception as e:  # noqa: BLE001 - un DB assente o illeggibile non deve fermare il riepilogo
        rows = []
        print(f"⚠️ Errore lettura DB: {e}")

    # Aggregazione
    total_input = 0
    total_output = 0
    for row in rows:
        bot, modello, inp, out = row
        total_input += inp or 0
        total_output += out or 0
        totals["bots"][bot] = totals["bots"].get(bot, 0) + (inp or 0) + (out or 0)
        totals["modelli"][modello] = totals["modelli"].get(modello, 0) + (inp or 0) + (out or 0)

    # Costi stimati (free-tier: $0.00; altrimenti tabella prezzi)
    costo_usd = 0.0
    costo_eur = 0.0  # semplificato: free-tier

    # Output 2-3 righe
    lines = [
        f"Totale token: ~{total_input + total_output} (input: {total_input}, output: {total_output})",
        f"Costo: ${costo_usd:.2f} EUR {costo_eur:.2f}",
        f"Giorno: {RUN_DATE}",
    ]

    for line in lines:
        print(line)

    # Salvataggio su Mem0 (semplificato: solo stampa, l'implementazione reale usa openbot.remember)
    print("\n--- Mem0 save (concetto) ---")
    print(
        f'add_memory({{"text": "Riassunto token {RUN_DATE}: {total_input + total_output} token, costo ${costo_usd:.2f}", "user_id": "utente", "agent_id": "OptimizerBot", "app_id": "openbot"}})'
    )
    print("--- Fine Mem0 save ---")

    # Marca la data della run
    with open(last_run_marker, "w") as f:
        f.write(RUN_DATE)


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: monitoraggio_token/monitoraggio_token.py [-h]")
        print("usage: monitoraggio_token/monitoraggio_token.py [-h]")
        raise SystemExit(0)
    main()
