# optimization/openbot/scripts/n8n/

> Richiede runtime OpenBot (routine, Mem0/openbot.db dove applicabile).

Ottimizzazione workflow n8n: riduce nodi ridondanti e consumo token nelle catene di automazione, con dry-run mode per testare modifiche prima di applicarle. Analizza la struttura dei nodi, identifica duplicati e suggerisce accorpamenti.

## Uso

Eseguito come routine `n8n-workflow-ottimizzazione` alle 19:10 Europe/Rome, oppure manualmente:

```bash
openbot.run_routine n8n-workflow-ottimizzazione
# oppure
python3 optimization/openbot/scripts/n8n/token-report-workflow.json
```

### Output atteso

```
Nodi analizzati: 24, Suggeriti rimozione: 6, Suggeriti accorpamento: 4
```

## Vincoli

- Orario fisso: 19:10 Europe/Rome (dopo routine modelli delle 19:00, prima langgraph 19:15).
- Output: massimo 2 righe (numero nodi analizzati + suggeriti).
- Modalità dry-run obbligatoria per prima esecuzione.
- Nessuna rimozione di nodi critical per la task (trigger o finale).

## Avvertenze

- I file JSON n8n contengono configurazioni complesse: fare backup prima di modifiche automatiche.
- Le modifiche proposte vanno verificate manualmente prima di essere applicate al workflow attivo.
