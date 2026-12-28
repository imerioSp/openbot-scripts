---
name: Limiti concorrenza turni OpenBot
description: "Mitiga gli errori «database is locked» di OpenBot riducendo i
  turni paralleli in openbot-host-turn-limits-v1.json, con backup e verifica.
  Usala quando più agenti girano insieme e i log mostrano lock o turni persi:
  busy_timeout non è alzabile, il limite di concorrenza è la soluzione."
---

## Procedura

1. **Misura il sintomo.** Cerca «database is locked» nei log dell'host e conta gli agenti attivi in parallelo: ti servono per motivare il valore scelto e per il confronto dopo la modifica.
2. **Controlla lo spazio disco per primo.** Se è quasi esaurito, segnalalo subito: aggrava i lock e può essere la causa reale.
3. **Non patchare il runtime per alzare busy_timeout.** È una costante fissa (100 ms nel runtime OpenCode), senza variabile né impostazione, quindi la modifica si perde a ogni aggiornamento. Non toccare il binario.
4. **Chiedi l'ok prima di modificare l'installazione** e spiega in una riga cosa farai. Senza ok, fermati alla diagnosi.
5. **Leggi la configurazione.** Apri `openbot-host-turn-limits-v1.json` nella configurazione dell'host OpenBot e annota i valori attuali dei turni paralleli (globali e per agente).
6. **Fai subito un backup:** `cp openbot-host-turn-limits-v1.json openbot-host-turn-limits-v1.json.bak`. Serve per ripristinare se il servizio non parte più.
7. **Imposta i limiti:** al massimo 6 turni in parallelo sul server e 2 per agente. Motivo: con molti agenti simultanei i picchi generano centinaia di lock; 6 li taglia senza fermare le routine, che al massimo aspettano in coda. Se numero di agenti o carico cambiano, adatta i valori mantenendo un rapporto di circa 3:1 tra limite server e limite per agente.
8. **Valida il file prima di applicarlo:** `jq . openbot-host-turn-limits-v1.json > /dev/null`. Un JSON rotto impedisce l'avvio.
9. **Riavvia o ricarica OpenBot** se la configurazione si legge all'avvio, poi verifica che i processi siano attivi con `pgrep`/`ps`.
10. **Controlla i log dopo la modifica:** non devono comparire nuovi errori «database is locked».
11. **Ricontrolla dopo 24 ore.** Se i lock tornano, proponi una patch del runtime o un aggiornamento upstream con retry sul lock; non alzare busy_timeout a mano.
12. **Riavvio automatico quando inattivo (se richiesto a parte):** verifica `scripts/watch-idle-update.sh`; deve aspettare due controlli consecutivi a zero turni, aggiornare via HomeCloud e spegnersi dopo 24 ore o se non c'è nulla da installare. È un intervento separato dai limiti di concorrenza: non confonderli.

## Come vuole il risultato

Rispondi in italiano, breve. Per ogni voce indica lo stato (fatto o bloccato) e cosa serve dall'utente. Se hai cambiato un file, scrivi nome, valori prima → dopo e dove si trova il backup. Se un intervento richiede pagamenti o è irreversibile, fermati e chiedi. Non incollare chiavi, token o segreti nella risposta.

## Verifica

- `jq . openbot-host-turn-limits-v1.json` termina senza errori.
- I processi OpenBot sono attivi.
- Nessun nuovo «database is locked» nei log subito dopo la modifica e dopo 24 ore.
- Il backup è presente e ripristinabile.
- Se richiesto, il watcher per l'inattività è attivo e confermato nel log.
