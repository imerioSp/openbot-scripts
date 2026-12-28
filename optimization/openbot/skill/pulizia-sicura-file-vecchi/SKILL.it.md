---
name: Pulizia sicura file vecchi
description: Libera spazio su un server Linux eliminando in sicurezza cartelle e
  cache vecchie di almeno 5 giorni e checkout Git principali già pushati e
  ricostruibili. Usala quando il disco è pieno o per una pulizia periodica di
  /tmp, worktree e cache, senza toccare file in uso o dati non salvati.
---

# Pulizia sicura file vecchi

## Procedura

1. **Misura prima di toccare nulla.** Esegui `df -h` e annota spazio usato/libero e percentuale; poi `du -sh <zona>` sulle zone candidate. Senza la misura iniziale non puoi dimostrare quanto hai liberato.
2. **Elenca le zone candidate**, di solito: `/tmp`, worktree sotto `/tmp/opencode`, cache npm (`_cacache`, `_npx`), altre cache dei pacchetti. Non allargare ad altre zone senza motivo.
3. **Per ogni cartella verifica le condizioni prima di cancellarla.** Se una sola manca, saltala.
   - **Più vecchia di 5 giorni** (soglia minima): controlla la data di modifica, es. `find <dir> -maxdepth 0 -mmin +7200`. Una cartella modificata di recente può essere ancora attiva.
   - **Non aperta da processi**: usa `lsof +D <dir>` o `fuser -m <dir>`. Se qualche processo la tiene aperta, saltala anche se vecchia.
   - **Nessuna modifica Git non salvata**: se è un worktree, `git -C <dir> status --porcelain`. Se l'output non è vuoto, saltala.
4. **Checkout Git principali: cancellali anche se più recenti di 5 giorni, purché siano già pushati su GitHub.** Verifica tutte le condizioni: non in uso, pulito (`git status --porcelain` vuoto), senza stash (`git stash list` vuoto), rami e tag tutti presenti sul remoto (confronta `git branch -vv` e `git tag` con `git ls-remote`), nessun file sensibile (segreti, `.env`, chiavi, database). Se una condizione manca, saltalo; un repo con commit solo locali o con stash resta sotto la regola dei 5 giorni.
5. **Non toccare mai le copie di lavoro di altri agenti con modifiche non salvate**, anche se molto vecchie: sono dati non recuperabili. **Non cancellare mai file o cartelle delle competenze né il file di istruzioni dell'agente**: escludi qualsiasi nome che inizia con `skill` (incluse bozze, versioni vecchie o superate) e il file di istruzioni dell'agente (es. `AGENTS.md`); se una competenza non serve più, disattivala o aggiornala invece di eliminarla, perché eliminarla rimuove capacità necessarie agli agenti. Escludi sempre anche browser di test (`ms-playwright`, `puppeteer`, Chrome headless), database, configurazioni, segreti, workspace degli agenti e archivi di backup. Non toccarli nemmeno se vecchi: servono ai tool o sono reversibili solo se conservati.
6. **Conserva le cache `uv` e `pip` recenti** (file più giovani di 5 giorni): si rigenerano da sole ma rallenterebbero le prossime installazioni.
7. **Chiedi conferma per ciò che è ambiguo o grande.** Se una cartella supera circa 1 GB, è un archivio o non sai cosa contiene, riportala all'utente e attendi il via prima di eliminarla.
8. **Elimina solo le cartelle confermate**: `rm -rf <dir>` una alla volta, mai con un glob ampio. Per le cache puoi cancellare solo i file vecchi: `find <cache> -type f -mmin +7200 -delete`. Per un worktree Git usa `git worktree remove <dir>` invece di `rm -rf`, così i metadati Git restano coerenti.
9. **Se la pulizia è automatizzata, aggiorna routine e script esistenti** invece di crearne di nuovi: due versioni con soglie diverse continuerebbero a cancellare con la regola sbagliata. Allinea la soglia a 5 giorni. Dopo la modifica verifica la sintassi dello script (es. `bash -n <script>`) prima di riattivare la routine.
10. **Misura dopo.** Riesegui `df -h`, calcola i MB/GB liberati e verifica che i processi in corso funzionino ancora.

## Come vuole il risultato l'utente

- Risposta breve in italiano con una tabella: zona, quanto liberato.
- Riga finale con disco prima/dopo (es. da 60% a 52%, GB usati e liberi).
- Elenco esplicito delle cartelle saltate, ciascuna con il motivo (in uso, modifiche Git non salvate, troppo recente, backup da conservare).
- Avviso se il disco resta sopra il 75%.

## Come controllare

- `df -h` mostra davvero l'aumento atteso di spazio libero.
- I processi che usavano le cartelle saltate sono ancora attivi.
- I worktree e le copie di lavoro conservati hanno ancora le loro modifiche Git, incluse quelle di altri agenti.
- Ogni cartella saltata compare nel resoconto con una motivazione.
- Lo script aggiornato supera il controllo di sintassi (`bash -n`).
