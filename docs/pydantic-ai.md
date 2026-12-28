# optimization/openbot/scripts/pydantic-ai/

> Richiede runtime OpenBot (routine, Mem0/openbot.db dove applicabile).

Schemi typed (pydantic) per prompt e usage records: validazione, documentazione auto-generata e riduzione errori di formattazione. Genera/aggiorna schemi typed per tutti i prompt degli agenti (system + user template con `{{input}}`), validando la presenza di `{{input}}` e stimando i token.

## Uso

Eseguito come routine `pydantic-schema-prompt` alle 18:45 Europe/Rome, oppure manualmente:

```bash
openbot.run_routine pydantic-schema-prompt
# oppure
python3 optimization/openbot/scripts/pydantic-ai/schemas.it.py
```

### Output atteso

```
Prompt processati: 8, Errori: 0
Percorso: optimization/openbot/scripts/pydantic-ai/prompt_schema.json
```

## Vincoli

- Orario fisso: 18:45 Europe/Rome (prima della routine modelli delle 19:00).
- Ogni prompt deve avere `{{input}}` nel template user (obbligatorio).
- I tag sono suggeriti automaticamente ma modificabili dall'utente.
- Costo: 1 call API per prompt (minimo), batch mode per >5 prompt.

## Note

- Ispirazione da `pydantic/pydantic-ai`.
- Gli schema sono condivisi via Mem0 e riutilizzabili per generare documentazione automatica.
