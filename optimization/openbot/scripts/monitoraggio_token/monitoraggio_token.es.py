#!/usr/bin/env python3
"""Script de monitorización del consumo diario de tokens.

Ejecuta el resumen de tokens del día anterior (run después de medianoche)
y guarda un breve resumen en Mem0. Salida: 2-3 líneas esenciales para Telegram.

Uso:
    python monitoraggio_token.py
    # o vía routine: openbot.run_routine monitoraggio-consumi-token-giornaliero
"""

import os
import sqlite3
import sys
from datetime import datetime, timedelta

# Rutas (OpenBot local working dir)
AGENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR", "/data/OpenBot/Shared")
DB_PATH = os.path.join(SHARED_DIR, "openbot.db")
# MEM0_DB_PATH = os.path.join(SHARED_DIR, "mem0.db")  # opcional

# Ejecución después de medianoche: ieri = día anterior a la fecha del run
# Si se ejecuta después de medianoche, ayer; si no, hoy (si ya pasó la ventana 00:25)
now = datetime.now()
if now.hour >= 1:  # después de las 01:00, ayer está completo
    RUN_DATE = (now - timedelta(days=1)).strftime("%Y-%m-%d")
else:  # antes de las 01:00, hoy (datos aún no escritos)
    RUN_DATE = now.strftime("%Y-%m-%d")


def main():
    # Comprobar si ya se ejecutó hoy
    # (comprobación simple: si el archivo .last-run existe y tiene la fecha de hoy, omitir)
    last_run_marker = os.path.join(AGENT_DIR, ".last-token-run")
    if os.path.exists(last_run_marker):
        with open(last_run_marker, "r") as f:
            last_date = f.read().strip()
        if last_date == RUN_DATE:
            print("✅ Ya ejecutado hoy. Sin repeticiones.")
            return

    # Lectura desde openbot.db
    totals = {"input": 0, "output": 0, "bots": {}, "modelli": {}}
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        # Consulta: periodo 00:00-24:00 de ayer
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
    except Exception as e:  # noqa: BLE001 - una DB ausente o ilegible no debe detener el resumen
        rows = []
        print(f"⚠️ Error de lectura DB: {e}")

    # Agregación
    total_input = 0
    total_output = 0
    for row in rows:
        bot, modello, inp, out = row
        total_input += inp or 0
        total_output += out or 0
        totals["bots"][bot] = totals["bots"].get(bot, 0) + (inp or 0) + (out or 0)
        totals["modelli"][modello] = totals["modelli"].get(modello, 0) + (inp or 0) + (out or 0)

    # Costes estimados (free-tier: $0.00; si no, tabla de precios)
    costo_usd = 0.0
    costo_eur = 0.0  # simplificado: free-tier

    # Salida 2-3 líneas
    lines = [
        f"Total tokens: ~{total_input + total_output} (input: {total_input}, output: {total_output})",
        f"Coste: ${costo_usd:.2f} EUR {costo_eur:.2f}",
        f"Día: {RUN_DATE}",
    ]

    for line in lines:
        print(line)

    # Guardado en Mem0 (simplificado: solo imprimir, la implementación real usa openbot.remember)
    print("\n--- Mem0 save (concepto) ---")
    print(
        f'add_memory({{"text": "Resumen tokens {RUN_DATE}: {total_input + total_output} tokens, coste ${costo_usd:.2f}", "user_id": "utente", "agent_id": "OptimizerBot", "app_id": "openbot"}})'
    )
    print("--- Fin Mem0 save ---")

    # Marcar la fecha del run
    with open(last_run_marker, "w") as f:
        f.write(RUN_DATE)


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: monitoraggio_token/monitoraggio_token.py [-h]")
        print("usage: monitoraggio_token/monitoraggio_token.py [-h]")
        raise SystemExit(0)
    main()
