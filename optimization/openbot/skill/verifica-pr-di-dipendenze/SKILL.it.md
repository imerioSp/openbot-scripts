---
name: verifica-pr-di-dipendenze
description: Prima di dire che una PR di dipendenze è mergiabile, controlla che titolo e diff siano coerenti, che il lockfile corrisponda, che la versione nuova sia compatibile con i pacchetti che la usano, che non introduca advisory noti e che i test reali passino. Usala quando approvi o rivedi un aggiornamento di pacchetto.
---

# Verifica delle PR di dipendenze

## Esito atteso
Un sì o no motivato sulla PR, basato sul diff reale e su test eseguiti, non sul titolo.

## Procedura
1. Leggi titolo, descrizione e diff: il pacchetto e la versione dichiarati nel titolo devono essere gli stessi che cambiano nel diff e nel lockfile.
2. Cerca aggiornamenti non dichiarati: altri pacchetti, script, pin o file generati toccati insieme alla dipendenza.
3. Verifica la compatibilità con chi usa il pacchetto: controlla i vincoli dei dipendenti (`pip check`, `npm ls <pkg>`, `poetry show --tree` o equivalente), i peer range dichiarati (es. `typescript-eslint` richiede `typescript <6.1.0`) e le note di rilascio per breaking change. Un peer range violato può far sparire un plugin dal lockfile in silenzio: controlla anche cosa viene RIMOSSO, non solo cosa viene aggiunto.
4. Controlla gli advisory noti per vecchia e nuova versione (es. OSV, `npm audit`, `pip-audit`): un bump che chiude una vulnerabilità è un motivo in più per approvare; uno che ne introduce una è un blocco.
5. Esegui ciò che il pacchetto tocca: import, build, test mirati e, se ragionevole, la suite completa.
6. Se qualcosa è incompatibile, riporta il vincolo esatto che blocca (pacchetto, versione richiesta, versione installata) e l'alternativa più piccola.
7. Dai l'ok solo con dipendenza coerente, vincoli soddisfatti, nessun advisory nuovo e test verdi; altrimenti no-ok con il motivo.

## Vincoli
- Titolo e descrizione della PR non sono prove: contano diff, lockfile e test.
- Non aggiornare altri pacchetti di nascosto per far passare la PR.
- Riporta ciò che non hai potuto verificare.

## Verifica
Il verdetto cita i test eseguiti, il controllo dei vincoli e l'esito advisory, oppure il blocco preciso trovato.
