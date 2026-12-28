---
name: Giocate giornaliere concorsi
description: Esegue le giocate giornaliere gratuite ai concorsi con il browser persistente OpenBot, senza acquisti, gestendo i CAPTCHA con il browser takeover e le conferme email, e riporta gli esiti in chat. Usala quando ci sono calendari o estrazioni da giocare ogni giorno.
---

## Procedura

1. Apri `openbot_browser` sulla sessione persistente e recupera le credenziali con `list_logins`; accedi con `submit_secret`. Non scrivere mai password, OTP o dati sensibili in chat.
2. Leggi il regolamento del concorso, se disponibile, per conoscere il limite di giocate e i requisiti di partecipazione.
3. Apri ogni sito dell'elenco giornaliero e verifica se c'è una giocata disponibile: per i calendari apri il giorno corrente e avvia il gioco; per le estrazioni controlla che il pulsante di gioco sia attivo.
4. Fai una sola giocata per sito. Se il pulsante è disattivato o il limite è già raggiunto, segna `già giocato` e non forzare in nessun modo.
5. Salta i concorsi che richiedono follow, like, commenti, DM o Story su Instagram o Facebook.
6. Non pagare, non acquistare, non attivare nuove newsletter e non modificare i consensi marketing.
7. Se compare un CAPTCHA, fermati su quel sito e chiedi all'utente di risolverlo con il browser takeover sulla scheda indicata (tab_id o titolo): non tentare di aggirarlo, perché la sessione resta nel browser e l'utente vede la stessa pagina. Appena ha finito, prendi uno snapshot fresco di quella scheda, riprendi dallo stesso punto senza ricompilare da capo, verifica l'esito e registralo.
8. Dopo l'invio, se serve una conferma via email (double opt-in), avvisa l'utente che deve cliccare il link nella casella email e segna l'iscrizione come incompleta finché non è confermata: senza quel clic l'iscrizione resta incompleta.
9. Se una password è errata o manca un dato, fermati su quel sito e riporta cosa serve per procedere.
10. Compila i moduli solo con i dati forniti dall'utente (contatti dal Vault OpenBot). Non inventare né dedurre dati mancanti.
11. Prima dell'invio controlla lo screenshot/snapshot del modulo compilato. Se la giocata è autorizzata dalla routine o dall'utente, procedi senza chiedere un'altra conferma; fermati solo per pagamento, acquisto, CAPTCHA, conferma email, password o dato mancante che solo l'utente ha. Non pagare e non acquistare mai.
12. Invia gli screenshot dei moduli compilati e degli esiti direttamente in chat quando servono a chiarire l'esito o un blocco.
13. Aggiorna il registro dei concorsi (tabella OpenBot o file nella cartella di lavoro) se esiste, con link, stato, esito e scadenza.
14. Chiudi con un solo messaggio in italiano: una riga per concorso con `vinto` / `non vinto` / `già giocato` / `saltato` / `in attesa di conferma email` / `bloccato` e il motivo breve. Se non c'è nulla da giocare, non scrivere nulla.

## Risultato atteso

- Un solo messaggio finale in italiano, sintetico, con una riga per concorso e l'esito.
- Screenshot degli esiti allegati in chat quando utili.
- Nessun pagamento o acquisto.
- Registro dei concorsi aggiornato, se esiste.
- Nessun dato sensibile, password o chiave in chat.
- I CAPTCHA risolti con il browser takeover e le conferme email tracciati fino alla chiusura.

## Verifica

- Controlla che ogni concorso abbia una riga con esito e motivo.
- Confronta gli esiti riportati con gli screenshot e con il registro.
- Se un sito è bloccato, la riga deve indicare cosa serve per sbloccarlo.
- Dopo un CAPTCHA risolto, controlla di aver preso uno snapshot fresco e di aver registrato l'esito.
- Per ogni double opt-in, controlla che l'iscrizione sia segnata incompleta finché l'utente non conferma il clic sull'email.
