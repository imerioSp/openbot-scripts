---
name: Connettori Google via Composio
description: "Genera link di autorizzazione Composio (connect.composio.dev/link/...) per collegare Gmail, Google Drive e YouTube senza usare il browser, con scadenza breve e verifica dell'attivazione; gestisce pi? account distinti per indirizzo."
---

# Connettori Google via Composio

## Procedura
1. Per ogni servizio richiesto (Gmail, Google Drive, YouTube) e per ogni account, genera un link Composio `connect.composio.dev/link/...` tramite lo strumento di connessione Composio.
   - Non tentare di completare l'autorizzazione via browser: la pagina Google va aperta solo dall'utente.
2. Invia tutti i link in un unico messaggio, elencati per servizio e per account. Indica scadenza (entro 10 minuti): un link scaduto va rigenerato, non riusato.
3. Chiedi all'utente di autorizzare ciascun link con l'account Google corretto e di rispondere "fatto" dopo ogni autorizzazione.
4. Dopo ogni conferma, verifica subito con lo strumento Composio l'attivazione del connettore. Conferma quali account risultano attivi prima di dichiarare concluso.
5. Per ogni account successivo al primo, genera nuovi link dedicati.
   - Non assegnare alias: il connettore non li accetta; gli account si distinguono per indirizzo.
   - Non riusare i link di account gi? collegati (ogni autorizzazione vale per un solo account).
   - Chiedi conferma di quale account risulta attivo dopo l'autorizzazione.
6. Dopo ogni verifica, ripulisci con lo strumento Composio le connessioni rimaste in attesa (i link non usati restano pending e confondono lo stato).
7. Al termine, l'uso avviene direttamente via connettore, senza aprire il browser.

## Vincoli
- Nessun secret in chat.
- Non dichiarare "collegato" senza verifica Composio.

## Verifica
- Ogni connettore risulta attivo nello stato Composio.
- L'utente ha confermato l'account corretto per ogni collegamento.
- Account identificati per indirizzo, senza alias.
- Connessioni in attesa rimosse.
