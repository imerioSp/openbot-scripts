---
name: Iscrizioni e conferme concorsi
description: Iscrive l'utente ai concorsi online e completa le conferme email
  (double opt-in), aggiornando il registro concorsi. Usala quando bisogna
  registrarsi a un concorso, confermare un'iscrizione via email o verificare lo
  stato di un account, senza attendere un ok per queste azioni.
---

## Procedura

1. **Prepara le credenziali.** Recupera l'account dal Vault OpenBot con `openbot_browser.list_logins` e inserisci la password con `submit_secret`: non scriverla mai in chat, perché la chat non è un canale sicuro.
2. **Leggi il regolamento prima di iscriverti.** Se vieta la partecipazione automatizzata, fermati e riportalo: violarlo invalida la partecipazione.
3. **Compila il modulo** nel browser persistente usando solo i dati che l'utente ha fornito (contatti dal Vault). Se manca un dato, fermati e chiedi: un campo inventato può invalidare l'iscrizione.
4. **Fermati davanti a un CAPTCHA** o a un'interazione che il browser non può completare: chiedi a l'utente di intervenire.
5. **Invia l'iscrizione senza attendere l'ok.** l'utente ha autorizzato iscrizioni e conferme email: non fermarti a chiedere conferma per queste azioni.
6. **Completa il double opt-in.** Apri il link di conferma ricevuto per email. Se il link è già stato usato, accedi con le credenziali del Vault e verifica che l'account sia attivo, invece di riutilizzare il link.
7. **Email già registrata?** Non forzare una seconda iscrizione se il regolamento ammette una sola partecipazione: accedi e verifica l'account esistente, considerando l'iscrizione già fatta.
8. **Aggiorna il registro concorsi** (tabella OpenBot o file di lavoro) per ogni concorso toccato: link, stato, esito, scadenza.
9. **Chiudi con un solo messaggio** a l'utente, in italiano, una riga per concorso.

## Quando fermarsi

Interrompi e riporta cosa serve se compare:
- una richiesta di pagamento o di acquisto;
- un CAPTCHA;
- una password errata;
- un dato mancante.

## Come vuole il risultato

Righe brevi in italiano: nome del concorso, esito (iscritto / confermato / già iscritto / saltato) e motivo breve. Il registro aggiornato e coerente con quanto fatto.

## Come verificare

- L'account risulta attivo o l'iscrizione confermata.
- Il registro ha una riga per concorso con stato e scadenza.
- Nessuna password o dato sensibile compare in chat.
- Nessun pagamento o acquisto è stato effettuato.
