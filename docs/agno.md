# optimization/openbot/scripts/agno/

> Richiede runtime OpenBot (routine, Mem0/openbot.db dove applicabile).

Integrazione memoria persistente: gestisce cross-turn memory persistence e registrazione schema prompt in Mem0, riducendo perdite contesto tra turni. Carica le memorie attive da Mem0, verifica coerenza, stima token e tagga automaticamente le memorie.

## Uso

Eseguito come routine `agno-memory-integrazione` alle 18:30 Europe/Rome, oppure manualmente:

```bash
openbot.run_routine agno-memory-integrazione
# oppure
python3 optimization/openbot/scripts/agno/agno-memory.it.py
```

### Output atteso

```
Memorie processate: 12, Errori: 0
Percorso schema: optimization/openbot/scripts/agno/prompt_schema.json
```

## Vincoli

- Orario fisso: 18:30 Europe/Rome (prima della routine modelli delle 19:00).
- Ogni memoria deve avere `user_id` e `agent_id` obbligatori.
- I tag sono suggeriti automaticamente ma modificabili dall'utente.
- Costo: 1 call API per memoria (minimo), batch mode per >5 memorie.

## Note

- Ispirazione da `optimization/openbot/scripts/agno/agno-memory.it.py`.
- Stima: 15-20% in meno ridondanze per perdite contesto evitate.
