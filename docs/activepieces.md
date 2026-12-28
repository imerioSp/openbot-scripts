# optimization/openbot/scripts/activepieces/

> Richiede runtime OpenBot (routine, Mem0/openbot.db dove applicabile).

Ottimizzazione flussi Activepieces: alternativa leggera a Composio per operazioni di automazione, con stima di ~75% app in meno rispetto a Composio. Elenca le automazioni attive, verifica l'overlap con altri servizi (es. Buffer vs Metricool) e propone di mantenere uno solo dei servizi sovrapposti.

## Uso

Eseguito come routine `activepieces-ottimizza-flussi` alle 19:00 Europe/Rome, oppure manualmente:

```bash
openbot.run_routine activepieces-ottimizza-flussi
# oppure
python3 optimization/openbot/scripts/activepieces/activepieces.it.py
```

### Output atteso

```
Automazioni revisionate: 5
Riduzioni consigliate: 2 (sovrapposizioni Buffer/Metricool)
```

## Vincoli

- Orario fisso: 19:00 Europe/Rome (dopo routine modelli delle 19:10).
- Output: massimo 2 righe (numero automazioni + sintesi).
- Mantenere un solo servizio di pianificazione per evitare sovrapposizioni.
- Nessuna modifica a automazioni in esecuzione senza approvazione.

## Note

- Ispirazione da `optimization/openbot/scripts/activepieces/activepieces.it.py`.
- Si integra con la routine "Verifica settimanale usage Mem0" per tracciare i risparmi accumulati.
- Stima: 10-15% in meno chiamate ridondanti.
