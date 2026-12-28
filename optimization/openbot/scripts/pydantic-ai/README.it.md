name: pydantic-schema-prompt
description: "Script per schemi typed (pydantic) di prompt e usage records: validazione, documentazione auto-generata, riduzione errori di formattazione. Si integra con Mem0 per tracking risparmio token."

version: 1

## Procedura

1. **Esegui la routine** alle 18:45 Europe/Rome (oppure manualmente: `openbot.run_routine pydantic-schema-prompt`).
2. **Lo script genera/aggiorna** gli schemi typed per tutti i prompt degli agenti (system + user template con {{input}}).
3. **Per ogni prompt:**
   - Validazione: controllo che `{{input}}` sia presente
   - Stima token approssimativa (1 token ≈ 4 caratteri italiano)
   - Tag automatici in base al contenuto (italiano, conciso, wcag, etc.)
4. **Salvataggio:** tutti gli schemi salvati in `shared/openbot-scripts/pydantic-ai/prompt_schema.json`.
5. **Output:** stampare 1 riga con numero prompt processati e 1 riga con eventuali errori di validazione.
6. **Integrazione Mem0:** i nuovi schema vengono registrati in Mem0 con `add_memory({text: "Schema prompt nuovo: ID X, Y token stimati, tag Z", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.

## Vincoli
- Orario fisco: 18:45 Europe/Rome (prima della routine modelli delle 19:00).
- Ogni prompt deve avere `{{input}}` nel template user (obbligatorio).
- I tag sono suggeriti automaticamente ma modificabili dall'utente.
- Costo: 1 call API per prompt (minimo), batch mode disponibile per >5 prompt.
- Formato output JSON rigoroso: nessun campo opzionale omitted senza motivo.

## Verifica
- Run manuale: `python schemas.it.py` deve stampare "Prompt salvati: N" e "Usage record valid: True/False".
- Run scheduled: la routine alle 18:45 Europe/Rome esegue i passi 2-5 automaticamente.
- Output atteso: esempio `Prompt processati: 8, Errori: 0` seguito dal percorso del file JSON.

## Note
- Ispirazione da `pydantic/pydantic-ai`: validazione dati type-safe per LLM workflow.
- Si integra con la routine "Verifica settimanale usage Mem0" per tracciare gli schema aggiornati.
- Compatibile con tutti gli agenti: gli schema sono condivisi via Mem0.
- Riutilizzabile: gli stessi schema possono essere usati per generare documentazione automatica.