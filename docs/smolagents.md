# optimization/openbot/scripts/smolagents/

> Richiede runtime OpenBot (routine, Mem0/openbot.db dove applicabile).

Ottimizzazione prompt con toolset essenziale (smolagents): riduce token e costo mantenendo qualità. Rimuove righe duplicate e placeholder eccessivi, istruzioni non essenziali e riduce a 1-2 esempi rappresentativi. Imposta un limite massimo di token (default 2000).

## Uso

Eseguito come routine `smolagents-ottimizza-prompt` alle 18:30 Europe/Rome, oppure manualmente:

```bash
openbot.run_routine smolagents-ottimizza-prompt
# oppure
python3 optimization/openbot/scripts/smolagents/smolagents.it.py
```

### Output atteso

```
Risparmio: 150 token (25% riduzione)
Prompt compresso salvato in .last-smolagents-YYYY-MM-DD
```

## Vincoli

- Orario fisso: 18:30 Europe/Rome (prima della routine modelli delle 19:00).
- Output: massimo 2 righe (prompt ottimizzato + meta).
- Riduzione token attesa: minimo 10%, target 30% per prompt lunghi.
- Nessuna rimozione di istruzioni critical per la task (es. regole WCAG, formati richiesti).

## Note

- Ispirazione da `huggingface/smolagents`.
- Il risparmio si accumula su Mem0.
