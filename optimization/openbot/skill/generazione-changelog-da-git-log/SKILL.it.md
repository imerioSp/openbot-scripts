---
name: Generazione changelog da git log
description: "Genera una bozza di changelog leggendo la cronologia git (git log) tra due riferimenti (tag, commit o intervallo): raggruppa i commit per tipo, segnala breaking change e produce note di rilascio in Markdown pronte da rivedere. Usala quando va preparato un changelog o le note di una release."
---

# Generazione changelog da git log

Usa questa skill quando devi preparare un changelog o le note di rilascio partendo dai commit git, senza inventare cambiamenti che non esistono nel log.

## Regole di base
- Lavora in sola lettura sul repository: non fare commit, tag, push o release.
- Non inventare voci: ogni punto del changelog deve corrispondere a un commit reale (indica hash breve o riferimento).
- Nessun segreto nei contenuti: se un messaggio di commit contiene un segreto, oscuralo e segnala il problema.
- Nessuna spesa e nessuna pubblicazione senza OK esplicito.

## Procedura

1. **Definisci l'intervallo.** Chiedi o ricava i due riferimenti: tag/commit di partenza e di arrivo (es. `v1.2.0..HEAD`, ultimo tag..HEAD). Conferma il branch corrente (`git status --short`, `git log --oneline -5`).
2. **Raccogli i commit.** Usa `git log --no-merges --pretty=format:'%h%x09%s%x09%an%x09%ad' --date=short <da>..<a>`. Se serve il corpo: `git show --name-only <hash>`. Per il confronto tra tag: `git log --oneline <tag1>..<tag2>`.
3. **Raggruppa le modifiche.** Classifica per tipo (feat, fix, docs, refactor, test, chore, perf, security). Se i messaggi seguono Conventional Commits, usa il prefisso; altrimenti deduci dal messaggio e dai file toccati, segnando l'incertezza.
4. **Evidenzia i punti importanti.** Separa i breaking change (`!` o `BREAKING CHANGE`), le correzioni di sicurezza e le migrazioni/azioni richieste agli utenti.
5. **Scrivi la bozza in Markdown.** Struttura consigliata: `## [versione] - YYYY-MM-DD`, poi sezioni `### Aggiunto`, `### Corretto`, `### Sicurezza`, `### Modifiche che richiedono azione` (solo quelle presenti). Una riga per voce, chiara e senza gergo inutile.
6. **Verifica.** Controlla che il numero di voci corrisponda ai commit rilevanti, che non ci siano duplicati e che date/versione siano corrette. Segnala commit ambigui da chiarire.

## Risultato atteso
- Una bozza di changelog in Markdown (file o messaggio) con l'intervallo usato, le sezioni per tipo e i riferimenti ai commit.
- Elenco dei commit ambigui o esclusi (merge, commit vuoti) con motivo.

## Verifica
- Ogni voce punta a un commit reale dell'intervallo.
- Nessuna modifica inventata; i punti incerti sono marcati "da confermare".
- Nessun commit/tag/push eseguito.
