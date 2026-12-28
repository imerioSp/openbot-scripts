---
name: Processi orfani ad alta CPU
description: Ferma e previene processi orfani che saturano la CPU,
  ricostruendone la causa dai log delle sessioni prima di dichiararli non
  recuperabili. Usala quando la CPU è al 100%, la load è alta o restano loop
  attivi dopo un test.
---

## Procedura

1. **Misura e identifica i candidati.** Esegui `ps -eo pid,ppid,pcpu,etimes,cmd --sort=-pcpu | head -20` e `pgrep -af 'while True'`. Considera sospetto un processo con CPU alta, PPID 1 (orfano adottato da init) e comando di loop.
   - Regola: un loop infinito non termina e non produce lavoro utile, quindi non aspettare che si chiuda da solo.

2. **Ricostruisci l'origine prima di dichiarare non recuperabile.** Leggi l'ora di avvio con `ps -o lstart= -p <pid>`, poi cerca il comando e quell'orario nei log delle sessioni OpenCode (`/data/.config/OpenBot/logs`, directory di sessione sotto `/tmp/opencode`), nella cronologia della shell e nel database di OpenCode. Confronta il numero di processi con `nproc`: più processi identici indicano un test parallelo.
   - Regola: dichiara il comando non recuperabile solo dopo aver controllato log, cronologia e database, e riporta cosa hai trovato e cosa manca.

3. **Termina in modo mirato.** Usa `kill -TERM <pid>` e, se il processo resta vivo dopo qualche secondo, `kill -KILL <pid>`.
   - Regola: non usare `kill %N`, perché nelle shell non interattive (`bash -c`) il job control non esiste e il kill fallisce.
   - Regola: non terminare processi che non hai identificato come loop orfani.

4. **Previeni nei test.** Lancia ogni test con processi lunghi sotto `timeout`, ad esempio `timeout 20 python3 -c 'while True: pass'`; in alternativa salva i PID di `$!` in un array e chiudili con un trap alla fine.
   - Regola: non nascondere l'errore di chiusura con `2>/dev/null`, altrimenti i loop restano orfani in silenzio; controlla sempre l'exit code.

5. **Verifica la pulizia.** Esegui `pgrep -af <pattern>` e controlla che i PID chiusi non compaiano più; ricontrolla `ps` e la load.
   - Regola: verifica sempre dopo la chiusura, perché un kill fallito non produce errore visibile.

6. **Automatizza solo i casi certi.** In `scripts/cleanup-tmp.sh` filtra con `ps -eo pid=,ppid=,pcpu=,etimes=,cmd=`, seleziona solo i loop esatti orfani (PPID 1) sopra l'80% di CPU da oltre un'ora e uccidili; segnala tutto il resto con PID e comando, chiedendo conferma.
   - Regola: un filtro largo rischia di uccidere processi legittimi.

7. **Rendi permanente la regola.** Aggiungi in `AGENTS.md` l'obbligo di usare `timeout` o i PID di `$!` e il divieto di `kill %N` nelle shell non interattive.

## Come vuole il risultato

Scrivi in italiano, in modo conciso: prima una riga su cosa stai per cambiare, poi cosa hai fatto e trovato. Riporta se era un loop, l'origine ricostruita, la prevenzione applicata e la verifica. Non toccare dati o file senza necessità e non condividere chiavi o segreti.

## Verifica

- `pgrep -af` non mostra più i loop chiusi e nessun altro processo è stato toccato.
- Load e CPU tornano a scendere.
- Il filtro automatico, provato con due loop orfani reali, uccide solo quelli.
