name: monitoraggio-consumi-token-giornaliero
description: "Skript für die tägliche Überwachung des Token-Verbrauchs: führt die Zusammenfassungs-Routine um 21:00 Europe/Rome aus, speichert den Output auf Mem0 mit Budget-Tracking, kurze Ausgabe für Telegram. Wiederverwendet die bereits im Speicher vorhandenen Daten (Budget 50K add/Monat, ~23% genutzt)."
version: 1

## Ablauf

1. **Routine ausführen** um 21:00 Europe/Rome (oder manuell: `openbot.run_routine monitoraggio-consumi-token-giornaliero`).
2. **openbot.db abfragen** (Tabelle agent_usage_records) für den Vortag 00:00-24:00.
3. **Gesamtwerte berechnen**: input, output, costo_usd, costo_eur pro Bot und Modell.
4. **Auf Mem0 speichern** mit `add_memory({text: "Riassunto token GiornoX: totale N token, M bot, costo $0.00 EUR 0.00", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.
5. **Kurze Ausgabe**: nur 2-3 wesentliche Zeilen ausgeben (Token-Gesamt, Kosten, ggf. Überschreitungen).
6. **Keine Daten erfinden**: wenn openbot.db leer ist, «Nessun dato disponibile per oggi» melden.

## Einschränkungen
- Feste Zeit: 21:00 Europe/Rome (nach dem Run um 00:25, die Daten des Vortags sind geschrieben).
- Mem0-Monatsbudget: 50K add/Monat ~23% genutzt (nicht überschreiten).
- Ausgabe: maximal 3 Zeilen, keine komplexe Tabelle.
- Schlüssel/Geheimnisse niemals im Chat: Vault oder Umgebungsvariablen (.env) verwenden.
- Idempotenz: wenn heute bereits ausgeführt, nicht wiederholen (Datum des vorherigen Runs prüfen).

## Prüfung
- Manueller Lauf: `python monitoraggio_token.de.py` muss 2-3 wesentliche Zeilen ausgeben.
- Geplanter Lauf: die Routine um 21:00 Europe/Rome führt die Schritte 2-5 automatisch aus.
- Erwartete Ausgabe: `Totale token: ~XXX (input+output). Costo: $0.00 EUR 0.00. Giorno: YYYY-MM-DD.`