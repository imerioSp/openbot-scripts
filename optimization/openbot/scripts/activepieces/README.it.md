name: activepieces-ottimizza-flussi
description: "Script Activepieces alternativa leggera a Composio: riduce overhead e consumo token per operazioni di automazione, con ~75% app in meno rispetto a Composio."

version: 1

## Procedura

1. **Esegui la routine** alle 19:00 Europe/Rome (oppure manualmente: `openbot.run_routine activepieces-ottimizza-flussi`).
2. **Lo script elenca** le automazioni attive e verifica l'overlap con altri servizi (es. Buffer vs Metricool).
3. **Per ciascuna automazione:**
   - Controlla se esiste una sovrapposizione con altri servizi di pianificazione social
   - Se sì, propone di mantenere l'uno o l'altro in base alle funzionalità
   - Aggiorna lo stato in `.last-activepieces-YYYY-MM-DD` nella cartella agente.
4. **Output:** stampare 1 riga con il numero automazioni revisionate e 1 rina con eventuali riduzioni consigliate.
5. **Integrazione Mem0:** automazioni revisionate registrate per tracking (budget 50K add/mese).

## Vincoli
- Orario fisso: 19:00 Europe/Rome (dopo routine modelli delle 19:10).
- Output: massimo 2 righe (numero automazioni + sintesi).
- Mantenere un solo servizio di pianificazione per evitare sovrapposizioni (Buffer e Metricool si sovrappongono).
- Nessuna modifica a automazioni in esecuzione senza approvazione.

## Verifica
- Run manuale: `python activepieces.it.py` deve stampare il numero di automazioni revisionate.
- Run scheduled: la routine alle 19:00 Europe/Rome esegue i passi 2-4 automaticamente.
- Output atteso: esempio `Automazioni revisionate: 5` seguito da eventuali raccomandazioni.

## Note
- Ispirazione da `activepieces/activepieces`: alternativa leggera a Composio.
- Si integra con la routine "Verifica settimanale usage Mem0" per tracciare i risparmi accumulati.
- Riduce consumo token evitando sovrapposizioni di servizio (stima: 10-15% in meno chiamate ridondanti).
- Compatibile con tutti gli agenti: le configurazioni sono condivise via Mem0.