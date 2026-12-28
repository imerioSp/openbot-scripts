name: agno-memory-integrazione
description: "Script agno per integrazione memoria persistente: gestisce cross-turn memory persistence e registrazione schema prompt in Mem0, riducendo perdite contesto tra turni."

version: 1

## Procedura

1. **Esegui la routine** alle 18:30 Europe/Rome (oppure manualmente: `openbot.run_routine agno-memory-integrazione`).
2. **Lo script carica** le memorie attive da Mem0 e verifica la coerenza cross-turn.
3. **Per ogni memoria:**
   - Controlla che `user_id` e `agent_id` siano presenti e coerenti
   - Stima token approssimativa (1 token ≈ 4 caratteri italiano)
   - Tag automatici in base al contenuto (italiano, conciso, wcag, etc.)
4. **Salvataggio:** tutti gli schema salvati in `shared/openbot-scripts/agno/prompt_schema.json`.
5. **Output:** stampare 1 riga con numero memorie processate e 1 riga con eventuali errori di validazione.
6. **Integrazione Mem0:** nuove memorie registrate con `add_memory({text: "Memoria agno ID X, Y token stimati, tag Z", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.

## Vincoli
- Orario fisso: 18:30 Europe/Rome (prima della routine modelli delle 19:00).
- Ogni memoria deve avere `user_id` e `agent_id` obbligatori.
- I tag sono suggeriti automaticamente ma modificabili dall'utente.
- Costo: 1 call API per memoria (minimo), batch mode disponibile per >5 memorie.
- Formato output JSON rigoroso: nessun campo opzionale omitted senza motivo.

## Verifica
- Run manuale: `python agno-memory.it.py` deve stampare "Memorie processate: N" e "Valid: True/False".
- Run scheduled: la routine alle 18:30 Europe/Rome esegue i passi 2-5 automaticamente.
- Output atteso: esempio `Memorie processate: 12, Errori: 0` seguito dal percorso del file JSON.

## Note
- Ispirazione da `agno/agno-memory`: memoria persistente per agenti.
- Si integra con la routine "Verifica settimanale usage Mem0" per tracciare le memorie aggiornate.
- Riduce consumo token evitando perdite contesto tra turni (stima: 15-20% in meno ridondanze).
- Compatibile con tutti gli agenti: le memorie sono condivise via Mem0.
- Riutilizzabile: gli stessi schema possono essere usati per generare documentazione automatica.