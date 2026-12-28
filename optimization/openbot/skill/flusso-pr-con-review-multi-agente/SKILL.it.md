---
name: Flusso PR con review multi-agente
description: "Gestisce una PR dall'apertura al merge con review multi-agente:
  apre la PR, avvisa Orchestratore che attiva CodeReviewBot, Test Engineer e
  Security Reviewer, e solo a check verdi ingaggia DevOpsBot per il merge. Usala
  per ogni PR."
---

# Flusso PR con review multi-agente

## Procedura

1. **Parti dal ticket.** Quando ricevi un'issue o un bug, procedi con la fix senza chiedere conferma; chiedi solo se mancano informazioni essenziali. Se più ticket descrivono lo stesso problema, verifica che siano duplicati e coprili con una sola patch citandoli tutti.

2. **Applica la correzione minima su branch dedicata.** Chiudi il ticket senza toccare codice non correlato: un diff ampio rallenta review e merge.

3. **Verifica in locale prima di aprire la PR.** Esegui lint, test suite del progetto e build; aggiungi test del comportamento corretto quando il fix lo richiede. Non aprire la PR con check locali rossi: la pipeline multi-agente ripartirebbe dagli stessi errori.

4. **Apri la PR.** Descrivi: ticket coperti con link, file modificati, sintomo e causa, fix, comandi e verifiche eseguite, cosa resta fuori scope. Non fare merge, deploy né spese in questo passaggio.

5. **Avvisa Orchestratore subito dopo l'apertura.** Non limitarti ad aspettare la revisione dell'utente: Orchestratore attiva CodeReviewBot (review del codice), Test Engineer (test suite del progetto) e Security Reviewer (review di sicurezza). Senza questo avviso la PR resta ferma.

6. **Gestisci gli esiti dei check.** Per ogni rilievo: correggi nella stessa PR se è nel perimetro; se è fuori scope o non bloccante, traccialo in un ticket separato e dichiaralo nella PR. Aggiorna la PR con i riferimenti ai ticket, citando quelli già esistenti invece di aprirne di nuovi per duplicati.

7. **Chiudi il flusso solo con tutti i check verdi.** Quando review del codice, test suite e sicurezza sono ok, Orchestratore ingaggia DevOpsBot per il merge. Il merge avviene solo dopo l'ok esplicito dell'utente: non mergiare tu, nemmeno a PR verde.

8. **Riporta l'esito.** Elenca PR con link, file modificati, verifiche eseguite, check completati e cosa resta aperto.

## Trappole

- Dopo la PR avvisa Orchestratore, non solo l'utente: senza avviso non partono review, test e sicurezza (passo 5).
- Non mergiare né deployare a check verdi: il merge passa da DevOpsBot e il deploy richiede ok esplicito (passi 4 e 7).
- Una security review senza vulnerabilità non chiude i rilievi non di sicurezza: smistali in ticket e decidi se sono in scope (passo 6).
- Non aprire nuove issue per problemi già tracciati: riferisci i ticket esistenti, anche quando sono duplicati (passi 1 e 6).
- Note non bloccanti (es. CSS) restano fuori dalla PR: dichiarale e tracciale, non allargare il diff (passi 2 e 6).

## Come vuole il risultato

- Sintesi breve in italiano, in apertura, con l'azione richiesta all'utente (di solito revisione e merge).
- Link alla PR e ai ticket, elenco dei file modificati, esito numerico di lint, test e build.
- Nessun deploy o spesa dichiarata se non richiesta; tono diretto.

## Come controllare

- PR aperta e aggiornata con tutti i riferimenti ai ticket.
- Orchestratore avvisato e i tre check (codice, test, sicurezza) eseguiti.
- Lint senza errori, test verdi, build ok.
- Merge solo dopo ok dell'utente; ticket aggiornati o chiusi.
