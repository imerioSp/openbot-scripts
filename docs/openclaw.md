# optimization/openbot/scripts/openclaw/

> Richiede runtime OpenBot (routine, Mem0/openbot.db dove applicabile).

Routing intenti messaggi chat: rileva l'intent di un messaggio in arrivo usando mapping parole chiave per 5 intent principali (`token_analysis`, `triage_jira`, `prompt_optimization`, `qa_test`, `social_post`) e dirotta al handler appropriato, riducendo chiamate API sbagliate e consumo token.

## Uso

Eseguito come routine `openclaw-route-messages` alle 19:00 Europe/Rome, oppure manualmente:

```bash
openbot.run_routine openclaw-route-messages
# oppure
python3 optimization/openbot/scripts/openclaw/openclaw.it.py
```

### Output atteso

```json
{"intent": "token_analysis", "handler": "OptimizerBot", "action": "Route to OptimizerBot for token analysis"}
```

## Vincoli

- Orario fisso: 19:00 Europe/Rome (dopo routine modelli delle 19:10).
- Output: 1 riga JSON per messaggio processato.
- Mapping parole chiave: 5 intent principali + default.
- Solo rilevazione keyword, nessuna chiamata API esterna.

## Note

- Ispirazione da `optimization/openbot/scripts/openclaw/openclaw.it.py`.
- Stima: 15-20% in meno chiamate errate.
