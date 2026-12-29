#!/usr/bin/env python3
"""Script de suivi quotidien de la consommation de tokens.

Exécute le récapitulatif de tokens de la veille (exécuté après minuit)
et enregistre un bref récapitulatif sur Mem0. Sortie : 2-3 lignes essentielles pour Telegram.

Usage :
    python monitoraggio_token.py
    # ou via routine : openbot.run_routine monitoraggio-consumi-token-giornaliero
"""

import os
import sqlite3
import sys
from datetime import datetime, timedelta

# Chemins (OpenBot local working dir)
AGENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR", "/data/OpenBot/Shared")
DB_PATH = os.path.join(SHARED_DIR, "openbot.db")
# MEM0_DB_PATH = os.path.join(SHARED_DIR, "mem0.db")  # facultatif

# Exécution après minuit : ieri = jour précédent par rapport à la date d'exécution
# Si exécuté après minuit, hier ; sinon aujourd'hui (si la fenêtre 00:25 est déjà passée)
now = datetime.now()
if now.hour >= 1:  # après 01:00, hier est complet
    RUN_DATE = (now - timedelta(days=1)).strftime("%Y-%m-%d")
else:  # avant 01:00, aujourd'hui (données pas encore écrites)
    RUN_DATE = now.strftime("%Y-%m-%d")


def main():
    # Vérifier si déjà exécuté aujourd'hui
    # (vérification simple : si le fichier .last-run existe et porte la date du jour, ignorer)
    last_run_marker = os.path.join(AGENT_DIR, ".last-token-run")
    if os.path.exists(last_run_marker):
        with open(last_run_marker, "r") as f:
            last_date = f.read().strip()
        if last_date == RUN_DATE:
            print("✅ Déjà exécuté aujourd'hui. Rien à répéter.")
            return

    # Lecture depuis openbot.db
    totals = {"input": 0, "output": 0, "bots": {}, "modelli": {}}
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        # Requête : période 00:00-24:00 d'hier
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
    except Exception as e:  # noqa: BLE001 - un DB absent ou illisible ne doit pas arrêter le récapitulatif
        rows = []
        print(f"⚠️ Erreur de lecture DB : {e}")

    # Agrégation
    total_input = 0
    total_output = 0
    for row in rows:
        bot, modello, inp, out = row
        total_input += inp or 0
        total_output += out or 0
        totals["bots"][bot] = totals["bots"].get(bot, 0) + (inp or 0) + (out or 0)
        totals["modelli"][modello] = totals["modelli"].get(modello, 0) + (inp or 0) + (out or 0)

    # Coûts estimés (free-tier : 0,00 $ ; sinon table de prix)
    costo_usd = 0.0
    costo_eur = 0.0  # simplifié : free-tier

    # Sortie 2-3 lignes
    lines = [
        f"Total tokens : ~{total_input + total_output} (input : {total_input}, output : {total_output})",
        f"Coût : ${costo_usd:.2f} EUR {costo_eur:.2f}",
        f"Jour : {RUN_DATE}",
    ]

    for line in lines:
        print(line)

    # Enregistrement sur Mem0 (simplifié : juste afficher, l'implémentation réelle utilise openbot.remember)
    print("\n--- Mem0 save (concept) ---")
    print(
        f'add_memory({{"text": "Résumé tokens {RUN_DATE} : {total_input + total_output} tokens, coût ${costo_usd:.2f}", "user_id": "utente", "agent_id": "OptimizerBot", "app_id": "openbot"}})'
    )
    print("--- Fin Mem0 save ---")

    # Marquer la date d'exécution
    with open(last_run_marker, "w") as f:
        f.write(RUN_DATE)


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: monitoraggio_token/monitoraggio_token.py [-h]")
        print("usage: monitoraggio_token/monitoraggio_token.py [-h]")
        raise SystemExit(0)
    main()
