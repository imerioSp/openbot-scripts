name: monitoraggio-consumi-token-giornaliero
description: "Script per il monitoraggio giornaliero dei consumi token: esegue la routine di riepilogo alle 21:00 Europe/Rome, salva l'output su Mem0 con budget tracking, output breve per Telegram. Riutilizza i dati già in memoria (budget 50K add/mese, ~23% usato)."
version: 1

## Procedura

1. **Esegui la routine** alle 21:00 Europe/Rome (oppure manualmente: `openbot.run_routine monitoraggio-consumi-token-giornaliero`).
2. **Interroga openbot.db** (tabella agent_usage_records) per il giorno precedente 00:00-24:00.
3. **Calcola totali**: input, output, costo_usd, costo_eur per bot e modello.
4. **Salva su Mem0** con `add_memory({text: "Riassunto token GiornoX: totale N token, M bot, costo $0.00 EUR 0.00", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.
5. **Output breve**: stampare solo 2-3 righe essenziali (totale token, costo, eventuali superamenti).
6. **Non inventare dati**: se openbot.db è vuoto, segnala "Nessun dato disponibile per oggi".

## Vincoli
- Orario fisso: 21:00 Europe/Rome (dopo la run delle 00:25, dati del giorno prima sono scritti).
- Budget mensile Mem0: 50K add/mese ~23% usato (non superare).
- Output: massimo 3 righe, nessuna tabella complessa.
- Chiavi/segreti mai in chat: usare Vault o variabili ambiente (.env).
- Idempotenza: se già eseguito oggi, non ripetere (check data run precedente).

## Verifica
- Run manuale: `python monitoraggio_token.it.py` deve stampare 2-3 righe essenziali.
- Run scheduled: la routine alle 21:00 Europe/Rome esegue i passi 2-5 automaticamente.
- Output atteso: `Totale token: ~XXX (input+output). Costo: $0.00 EUR 0.00. Giorno: YYYY-MM-DD.`