---
name: report-consumi-agenti
description: "Nutze sie, wenn der Nutzer oder Orchestrator fragen, wie viele Tokens und Credits die Agenten verbraucht haben (heute, gestern, pro Bot oder pro Modell), einen Vergleich zwischen Tagen oder wie verlässlich ein Modell ist. Liest die lokale OpenBot-Datenbank mit einem Python-Skript und gibt eine synthetische Tabelle mit einem Zuverlässigkeitsindex pro Modell zurück."
---

# Report: Agenten-Verbräuche

Ziel: echte Zahlen über die Verbräuche liefern, ohne sie zu erfinden und ohne den Browser zu öffnen.

## Datenquelle
- Lokale DB: Linux `/data/.config/OpenBot/openbot.db` (oder `~/.config/OpenBot/openbot.db`); Windows `%APPDATA%\OpenBot\openbot.db`. Tabelle `agent_usage_records` (nur lesen). Override: Variable `OPENBOT_DB`.
- Spalten: `agent_id`, `provider`, `model`, `occurred_at` (UTC), `tokens_json`, `estimated_cost_usd`, `rate_basis`.
- `tokens_json` Schlüssel: `uncachedInput`, `cachedInput`, `cacheCreation`, `output` (Gesamt = Summe der vier).
- Zuverlässigkeit: auch `projection_turns` (Status der Turns) und `agent_usage_activity` (Modell pro Turn).
- Kein OpenBot-Tool exponiert diese Zahlen: nutze immer diese Tabellen.

## Schritte
1. Führe `python3 scripts/usage_report.de.py` aus (auf Windows: `py`). Gibt Gesamtzahlen für heute und gestern (Zeitzone Europe/Rome), pro Bot und pro Modell, und am Ende die Zuverlässigkeit der Modelle aus.
2. Anderer Zeitraum: übergib die Daten `YYYY-MM-DD YYYY-MM-DD`.
3. Konvertiere `agent_id` in lesbare Namen mit `openbot.list_agents`.
4. Weise immer hin: die Tokens inklusive den Input im Cache; die Kosten sind 0, wenn die Modelle kostenlos sind.

## Zuverlässigkeit der Modelle (IA-Index)
Gemessen über die letzten 30 Tage (Variable `RELIABILITY_DAYS` zum Ändern des Fensters), pro Modell:

- **Leere Aufrufe**: Verbrauchsrecord mit 0 Tokens, also Aufrufe ohne nützliche Antwort. Quote = leer / Aufrufe.
- **Fehlgeschlagene Turns**: Turns mit Status `failed`, zugeordnet dem Modell, das bei der letzten Aktivität des Turns aktiv war. Quote = fehlgeschlagen / Turns. Die `interrupted`-Turns (von der Person gestoppt) zählen nicht.
- **Abbrüche**: Turns, in denen das Modell durch ein anderes Modell ersetzt wurde (Fallback). Quote = Abbrüche / Turns.

Formel: `IA = 100 - %leere Aufrufe - %fehlgeschlagene Turns - 0.5 x %Abbrüche`, begrenzt auf 0-100.

- **HOCH**: IA >= 90, **MITTEL**: 70-89, **NIEDRIG**: < 70.
- Unter 10 Samples (Aufrufe + Turns) ist das Modell "datos insuficientes": kein Urteil.
- Ein Turn mit mehreren Modellen zählt für jedes; der fehlgeschlagene geht nur an das letzte.
- Es ist ein Proxy: ein fehlgeschlagener Turn kann auch von Tool-Fehlern oder dem Kontext abhängen, nicht nur vom Modell. Mit wenigen Samples ist der Index rauschbehaftet.

## Einschränkungen
- Keine Schreiboperationen auf der Datenbank (nur SELECT).
- Eine einzige Nachricht an den Nutzer, kurze Tabelle (max. 10 Zeilen), auf Italienisch.
- Lies keinen Chat oder Transcript: die Zahlen kommen aus der Datenbank.
- Wenn die DB oder das Skript fehlt, melde es mit dem erwarteten Pfad und halte dich an den Stopp (erfinde keine Zahlen).
