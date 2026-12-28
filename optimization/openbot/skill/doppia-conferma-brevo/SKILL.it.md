---
name: Doppia conferma Brevo
description: "Configura la doppia conferma (DOI) di Brevo per le iscrizioni del
  sito: crea il template con il link di conferma, collega l'endpoint DOI al
  codice, imposta le variabili in produzione e verifica il flusso. Usala quando
  l'utente chiede di attivare la doppia conferma o quando un'iscrizione deve
  essere confermata via email."
---

# Doppia conferma Brevo

## Procedura
1. Verifica l'accesso all'account Brevo. Usa la sessione già aperta; se manca, chiedi all'utente di fare login (anche con Google) e non chiedere credenziali in chat. Controlla che il dominio del mittente sia verificato; se non lo è, fermati e riporta cosa manca. Non coinvolgere Configuratore: è una configurazione dell'account, non del PC.
2. Non cercare un interruttore `doppia conferma` nella UI: non esiste. Crea invece un template Brevo per la DOI, con oggetto e corpo chiari e il link di conferma esattamente `{{ params.DOIurl }}`.
   - Regola: usa solo quel segnaposto per il link, altrimenti il contatto non viene confermato davvero.
3. Annota l'ID numerico del template e passalo all'applicazione tramite la variabile d'ambiente `BREVO_DOI_TEMPLATE_ID`; imposta anche `SITE_URL` con l'URL pubblico dell'ambiente.
   - Regola: non hardcodare ID o URL nel codice, perché cambiano per ambiente e si aggiornano senza un nuovo deploy del codice.
4. Nel codice dell'iscrizione, chiama l'endpoint ufficiale DOI di Brevo (API v3, `POST /v3/contacts/doubleOptinConfirmation`) passando email, `templateId`, lista di destinazione e URL di redirezione. Leggi la chiave API da un secret d'ambiente.
   - Regola: non committare mai la chiave API e non scriverla nei log.
   - Regola: se `templateId` o URL mancano, l'endpoint risponde con errore; valida i parametri prima della chiamata.
5. Mantieni il comportamento precedente quando `BREVO_DOI_TEMPLATE_ID` non è configurato: iscrivi come prima e logga un avviso.
   - Regola: il fallback evita di rompere ambienti non ancora configurati.
6. Aggiungi test con Brevo simulato: verifica che venga chiamato l'endpoint DOI con il template corretto, che il link usi `{{ params.DOIurl }}` e che il fallback funzioni. Esegui test, lint e typecheck.
   - Regola: non inviare email reali nei test.
7. Fai commit su un branch dedicato e apri la PR. Non fare merge né deploy senza approvazione esplicita dell'utente.
8. Dopo il merge e il deploy autorizzati, imposta nel progetto Cloudflare Pages le variabili `BREVO_DOI_TEMPLATE_ID` e `SITE_URL` (valori nascosti) e ridistribuisci.
   - Regola: senza ridistribuzione restano i valori vecchi, anche quando le variabili sono state appena aggiunte.
   - Regola: controlla i valori prima di salvarli e non mostrarli in chat o nei log.
9. Verifica che il dominio risponda 200 e che `www` reindirizzi (301) all'URL pubblico.
   - Regola: se uno dei controlli fallisce, fermati e riportalo, perché la DOI non è raggiungibile.
10. Dopo la verifica del dominio, prova un'iscrizione reale con un indirizzo di test fornito dall'utente: verifica ricezione email, apertura del link e passaggio a contatto confermato nella lista Brevo.
   - Regola: senza deploy la DOI resta inattiva, quindi non dichiararla attiva prima di questa prova.
   - Regola: se l'utente non fornisce un indirizzo di test, dichiara che la prova non è stata fatta invece di dare la DOI per attiva.

## Risultato atteso
Rispondi in italiano, conciso. Indica: cosa è stato creato in Brevo, variabili d'ambiente necessarie, file e PR toccati, verifiche eseguite e cosa attende l'utente (merge, deploy, prova). Usa `Serve da te:` solo se c'è davvero un'azione dell'utente. Evita dettagli inutili e non ripetere ciò che è già stato detto da altri bot.

## Controllo finale
Prima di chiudere verifica: template con `{{ params.DOIurl }}`; ID in `BREVO_DOI_TEMPLATE_ID`; `SITE_URL` corretto; chiamata DOI con API key da secret; fallback presente; test verdi; nessun merge o deploy non autorizzato; variabili impostate nel progetto Pages e ridistribuzione fatta; dominio 200 e `www` che reindirizza; prova di iscrizione eseguita o dichiarata mancante.
