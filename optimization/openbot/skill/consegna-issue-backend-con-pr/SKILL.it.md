---
name: Consegna issue backend con PR
description: "Gestisce la consegna di una issue backend end-to-end: implementa i
  fix minimi, aggiunge test dedicati, esegue suite completa e bandit sui file
  toccati, apre la PR senza chiudere la issue, commenta l'esito e chiede a PR
  Approver di valutare e mergiare."
---

# Consegna issue backend con PR

## Procedura
1. Parti dal repo e dalla issue: leggi il brief e il codice coinvolto, identifica il comportamento atteso e i casi limite. Se il brief è ambiguo, chiedi solo il minimo indispensabile.
2. Implementa il fix minimo e mirato, coerente con lo stile del repo. Non allargare il perimetro.
3. Aggiungi test dedicati per ogni caso della issue: happy path, errori, idempotenza, assenza di job orfani o doppi invii quando pertinenti. I test devono fallire senza il fix.
4. Se i test richiedono un database reale, usa il PostgreSQL locale: avvia il cluster, crea un database dedicato, usa solo dati finti, poi ferma il cluster a fine lavoro.
5. Esegui la suite completa, non solo i test nuovi, e correggi le regressioni. Esegui `bandit` sui soli file toccati e sistema le segnalazioni introdotte o residue pertinenti.
6. Verifica il diff: niente file generati, segreti o modifiche non correlate.
7. Apri la PR verso il branch principale con titolo e corpo che collegano la issue, riassumono il fix e i test eseguiti. Non chiudere la issue.
8. Pubblica sulla issue un commento con l'esito: cosa è cambiato, test e bandit, link alla PR e stato della PR. Non incollare segreti.
9. Chiedi a PR Approver di valutare e mergiare la PR; non attendere un ok esplicito dell'utente. Passa i riferimenti della PR e il contesto necessario.
10. Quando PR Approver risponde, riporta l'esito: approvata e mergiata oppure motivi di blocco e check falliti. Se servono correzioni, aggiorna la PR e ripeti test e bandit sui file toccati.

## Regole e trappole
- Passo 2: non correggere più del necessario, perché allarghi il rischio e la review.
- Passo 3: non limitarti ai test della issue se tocchi percorsi condivisi, perché la suite completa può rivelare regressioni.
- Passo 4: non riusare il database di altri agenti, perché i dati si mescolano; non lasciare il cluster acceso.
- Passo 5: non dichiarare bandit pulito senza averlo eseguito sui file toccati, perché le segnalazioni restano nascoste.
- Passo 7: non chiudere la issue con la PR, perché la chiusura segue il flusso concordato.
- Passo 9: non aspettare approvazione umana se il processo prevede PR Approver, perché blocchi la consegna.

## Come deve essere il risultato
- PR piccola e focalizzata, con test e descrizione verificabile.
- Issue aggiornata con un commento sintetico e link alla PR.
- Nessun merge fatto da te: il merge lo fa PR Approver.
- Report finale conciso: issue, PR, modifiche, test, bandit, esito di approvazione e merge.

## Verifica
- I test nuovi coprono i casi della issue e la suite completa è verde.
- `bandit` sui file toccati non mostra segnalazioni residue pertinenti.
- La PR è aperta, collegata alla issue, con check CI avviati o verdi e senza chiusura della issue.
- Il commento sulla issue contiene esito e link alla PR.
- PR Approver ha dato esito; se bloccata, motivi e prossimi passi sono riportati.
