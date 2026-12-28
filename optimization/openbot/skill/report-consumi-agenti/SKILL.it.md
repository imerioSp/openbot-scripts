---
name: report-consumi-agenti
description: "Usala quando l'utente o Orchestratore chiedono quanti token e crediti hanno consumato gli agenti (oggi, ieri, per bot o per modello), un confronto tra giorni o quanto è affidabile un modello. Legge il database locale di OpenBot con uno script Python e restituisce una tabella sintetica con un indice di affidabilità per modello."
---

# Report consumi agenti

Obiettivo: dare numeri veri sui consumi, senza inventarli e senza aprire il browser.

## Fonte dei dati
- DB locale: Linux `/data/.config/OpenBot/openbot.db` (o `~/.config/OpenBot/openbot.db`); Windows `%APPDATA%\OpenBot\openbot.db`. Tabella `agent_usage_records` (sola lettura). Override: variabile `OPENBOT_DB`.
- Colonne: `agent_id`, `provider`, `model`, `occurred_at` (UTC), `tokens_json`, `estimated_cost_usd`, `rate_basis`.
- `tokens_json` chiavi: `uncachedInput`, `cachedInput`, `cacheCreation`, `output` (totale = somma delle quattro).
- Affidabilità: anche `projection_turns` (stato dei turni) e `agent_usage_activity` (modello per turno).
- Nessun tool OpenBot espone questi numeri: usa sempre queste tabelle.

## Passi
1. Esegui `python3 scripts/usage_report.it.py` (su Windows: `py`). Stampa totali di oggi e ieri (fuso Europe/Rome), per bot e per modello, e in fondo l'affidabilità dei modelli.
2. Periodo diverso: passa le date `YYYY-MM-DD YYYY-MM-DD`.
3. Converti `agent_id` in nomi leggibili con `openbot.list_agents`.
4. Segnala sempre: i token includono l'input in cache; i costi sono 0 quando i modelli sono free.

## Affidabilità dei modelli (indice IA)
Misurata sugli ultimi 30 giorni (variabile `RELIABILITY_DAYS` per cambiare la finestra), per modello:

- **Chiamate vuote**: record di consumo con 0 token, cioè chiamate senza risposta utile. Tasso = vuote / chiamate.
- **Turni falliti**: turni con stato `failed` attribuiti al modello attivo all'ultima attività del turno. Tasso = falliti / turni. I turni `interrupted` (fermati dalla persona) non contano.
- **Abbandoni**: turni in cui il modello è stato sostituito da un altro modello (fallback). Tasso = abbandoni / turni.

Formula: `IA = 100 - %chiamate vuote - %turni falliti - 0.5 x %abbandoni`, limitato a 0-100.

- **ALTA**: IA >= 90, **MEDIA**: 70-89, **BASSA**: < 70.
- Sotto 10 campioni (chiamate + turni) il modello è "dati insufficienti": nessun giudizio.
- Un turno con più modelli conta per ognuno; il fallito va solo all'ultimo.
- È un proxy: un turno fallito può dipendere anche da errori di strumenti o dal contesto, non solo dal modello. Con pochi campioni l'indice è rumoroso.

## Vincoli
- Nessuna scrittura sul database (solo SELECT).
- Un solo messaggio a l'utente, tabella breve (max 10 righe), in italiano.
- Non rileggere chat o transcript: i numeri escono dal database.
- Se il DB o lo script manca, riportalo con il percorso atteso e fermati (non inventare numeri).
