# optimization/openbot/scripts/hermes/

> Richiede runtime OpenBot (routine, Mem0/openbot.db dove applicabile).

Estrazione pattern ricorrenti da prompt e istruzioni agenti: rileva pattern strutturali (formato, tono, struttura), rimuove ripetizioni non essenziali e suggerisce ottimizzazioni per ridurre token mantenendo qualità. Salva gli pattern estratti in JSON.

## Uso

Eseguito come routine `hermes-extraction-patterns` alle 18:45 Europe/Rome, oppure manualmente:

```bash
openbot.run_routine hermes-extraction-patterns
# oppure
python3 optimization/openbot/scripts/hermes/skills-patterns.it.py
```

### Output atteso

```
Pattern estratti: 8, Suggerimenti: 3
Percorso: optimization/openbot/scripts/hermes/extracted-patterns.json
```

## Vincoli

- Orario fisso: 18:45 Europe/Rome (prima della routine modelli delle 19:00).
- Ogni pattern deve avere un'etichetta identificativa univoca.
- Le ottimizzazioni sono suggerite ma non imposte: decisione finale all'utente.
- Costo: 1 call API per batch di prompt (minimo), batch mode per >10 prompt.

## Note

- Ispirazione da `optimization/openbot/scripts/hermes/skills-patterns.it.py`.
- Stima: 10-15% in meno per prompt lunghi.
