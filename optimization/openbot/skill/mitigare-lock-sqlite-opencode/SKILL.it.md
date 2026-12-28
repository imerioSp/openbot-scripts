---
name: Mitigare lock SQLite OpenCode
description: Mitiga gli errori «database is locked» di OpenCode limitando la
  concorrenza dei turni invece di modificare il binario. Usala quando il log
  mostra lock SQLite ricorrenti con più agenti in parallelo.
---

# Mitigare lock SQLite OpenCode

## Procedura

1. **Misura prima di agire.** Conta gli errori `database is locked` nel log (`/data/.local/share/opencode/log/opencode.log`) e controlla lo spazio disco con `df -h /data`: se il disco è quasi pieno, libera spazio prima di tutto il resto, perché un disco pieno genera lock anche con poca concorrenza.
2. **Verifica il busy_timeout.** Cerca nel runtime con `grep "OPENCODE_DB_BUSY_TIMEOUT_MS" app.asar` (o nel path equivalente dell'installazione).
3. **Non patchare il binario** se il timeout è una costante compilata (100 ms): la patch si perde a ogni aggiornamento e non è una soluzione durevole.
4. **Fai un backup** della configurazione prima di modificarla: copia `/data/.config/OpenBot/openbot-host-turn-limits-v1.json` in un file `.bak`.
5. **Limita la concorrenza** nel JSON, mantenendo `limitPolicy` su `wait` così le richieste eccedenti restano in coda invece di fallire:
   ```json
   {"version":1,"turnLimit":6,"agentTaskLimit":2}
   ```
   `turnLimit` taglia i picchi di turni simultanei; `agentTaskLimit` evita che un solo agente monopolizzi gli slot. Se numero di agenti o carico cambiano, adatta i valori mantenendo un rapporto di circa 3:1 tra limite del server e limite per agente.
   Valida il file prima di applicarlo con `jq . <file> > /dev/null`: un JSON rotto impedisce l'avvio.
6. **Verifica che OpenBot sia attivo** e abbia letto la nuova configurazione (processi in esecuzione, JSON valido).
7. **Riconta gli errori** nel log dopo la modifica e confrontali con il conteggio iniziale. La finestra di osservazione breve non basta: ricontrolla dopo almeno 24 ore prima di dichiarare il problema risolto.

## Regole

- Non modificare il binario per cambiare il timeout: la modifica non sopravvive agli aggiornamenti.
- Non editare la configurazione senza backup.
- Preferisci ridurre la concorrenza piuttosto che toccare il database.
- Il riavvio/aggiornamento automatico quando OpenBot è inattivo (`scripts/watch-idle-update.sh`) è un intervento separato: verificalo solo se richiesto, non confonderlo con la mitigazione dei lock.
- Se dopo la mitigazione gli errori continuano, controlla di nuovo disco e numero di agenti in parallelo prima di abbassare ancora i limiti.

## Risultato atteso

Un report breve in italiano: configurazione applicata (valori di `turnLimit` e `agentTaskLimit`), conteggio errori prima e dopo, stato dei processi, e l'avvertenza che la verifica va ripetuta nelle 24 ore successive. Se il timeout non è modificabile, dillo esplicitamente invece di tentare una patch.
