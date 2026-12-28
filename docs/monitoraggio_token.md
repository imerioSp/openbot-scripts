# optimization/openbot/scripts/monitoraggio_token/

> Richiede runtime OpenBot (routine, Mem0/openbot.db dove applicabile).

Monitoraggio giornaliero dei consumi token: esegue la routine di riepilogo alle 21:00 Europe/Rome, interroga `openbot.db` (tabella `agent_usage_records`) per il giorno precedente, calcola totali (input, output, costo_usd, costo_eur) per bot e modello, e salva su Mem0 con budget tracking.

## Uso

Eseguito come routine `monitoraggio-consumi-token-giornaliero` alle 21:00 Europe/Rome, oppure manualmente:

```bash
openbot.run_routine monitoraggio-consumi-token-giornaliero
# oppure
python3 optimization/openbot/scripts/monitoraggio_token/monitoraggio_token.it.py
```

### Output atteso

```
Totale token: ~XXX (input+output). Costo: $0.00 EUR 0.00. Giorno: YYYY-MM-DD.
```

## Vincoli

- Orario fisso: 21:00 Europe/Rome (dopo la run delle 00:25).
- Budget mensile Mem0: 50K add/mese (~23% usato).
- Output: massimo 3 righe, nessuna tabella complessa.
- Idempotenza: se già eseguito oggi, non ripetere.

## Note

- Non inventare dati: se `openbot.db` è vuoto, segnala "Nessun dato disponibile per oggi".
