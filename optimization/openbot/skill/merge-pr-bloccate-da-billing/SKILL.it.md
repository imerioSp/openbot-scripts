---
name: Merge PR bloccate da billing
description: "Gestisce le PR bloccate solo dal limite di spesa o da pagamenti
  falliti di GitHub Actions: le separa dai fallimenti reali, chiede l'ok a
  l'utente e fa eseguire a DevOpsBot l'admin merge, risolvendo gli eventuali
  conflitti successivi. Usala quando i check rossi di più PR dipendono dalla
  fatturazione di Actions."
---

# Merge PR bloccate da billing

## Procedura

1. **Verifica l'identità GitHub** con `get_me` prima di qualsiasi scrittura. Usa il connettore GitHub di Composio; passa al connettore MCP solo se Composio non riesce. Non scrivere se l'identità non è quella attesa.

2. **Elenca le PR indicate** e per ognuna leggi `mergeable_state`, check richiesti, annotazioni dei job e review. Se il branch è dietro `main`, aggiornalo solo quando i nuovi check possono davvero partire.

3. **Classifica ogni check rosso**:
   - è un blocco di billing se le annotazioni dei job parlano di pagamenti falliti o spending limit, e i job non eseguono passi reali;
   - è un fallimento reale se c'è un test rosso o in timeout, un errore di build, lint, tipo o dipendenze.
   Se trovi un fallimento reale, escludi quella PR dal merge e assegna il fix all'agente responsabile indicando PR, check e file/riga disponibili.

4. **Non assegnare fix di codice per il solo billing.** Raccogli le PR bloccate solo da billing, spiega a l'utente che serve sbloccare Billing & plans di GitHub e chiedi l'ok esplicito per l'admin merge. Senza ok esplicito non procedere.

5. **Con l'ok di l'utente, incarica DevOpsBot** di fare l'admin merge delle sole PR indicate come bloccate da billing. Specifica che l'autorizzazione copre i check rossi dovuti al billing, che non deve fare force push e che deve ripristinare le protezioni del branch dopo i merge. Nota operativa: `gh pr merge --admin` da solo non bypassa i check obbligatori se `enforce_admins` è attivo; la procedura che funziona è leggere la protezione, salvare il valore ORIGINALE di `enforce_admins`, disattivarlo, fare il merge via API REST (`merge_method: merge`), poi rimettere il valore originale e verificarlo.

6. **Controlla gli esiti.** Se un merge genera conflitti, risolvili tenendo la versione più completa del documento o il superset dei dati; verifica coerenza di conteggi, chiavi uniche, formati e URL; fai push non-force e ripeti il merge.

7. **Riporta per ogni PR**: numero, esito (mergiata, bloccata, in attesa), SHA di merge se mergiata, motivo del blocco se bloccata. Se nulla è cambiato, non inviare messaggi.

## Regole e insidie

- Verifica sempre l'identità prima di una scrittura: eviti merge attribuiti all'utente sbagliato.
- Non trattare il billing come un bug di codice: assegneresti lavoro inutile agli agenti di sviluppo.
- Escludi sempre le PR con fallimenti reali: un admin merge non deve nascondere test o build rotti.
- Non fare admin merge senza ok esplicito di l'utente: è un'azione che bypassa i check.
- Non fare force push e non modificare codice fuori dai conflitti: il perimetro resta merge e risoluzione conflitti.
- Prima di disattivare `enforce_admins` salva il valore originale: alcuni repo lo hanno già disattivato, e riattivarlo "per sicurezza" cambierebbe la configurazione. Dopo il merge ripristina il valore originale e verificalo.
- Nella risoluzione dei conflitti non scegliere una parte alla cieca: confronta contenuto, completezza e dati, e conserva il superset.

## Formato del risultato

Rispondi in italiano, breve e secco, con una tabella o elenco per PR. Includi sempre numero PR, esito, SHA di merge e motivo del blocco. Aggiungi una riga finale solo per ciò che richiede ancora un'azione di l'utente.

## Verifica finale

Prima di chiudere controlla che: ogni PR indicata sia mergiata con SHA oppure bloccata con motivo; nessuna PR con fallimento reale sia stata mergiata; nessun force push sia stato fatto; nessuna modifica sia avvenuta fuori dai file in conflitto; le protezioni del branch siano tornate allo stato originale (stesso valore di `enforce_admins` di prima).
