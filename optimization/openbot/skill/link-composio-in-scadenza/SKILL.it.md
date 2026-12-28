---
name: Link Composio in scadenza
description: "Gestisce i link di connessione Composio scaduti o persi: riusa la connessione esistente, se serve ne genera uno nuovo e lo verifica. Usala quando un link connect.composio.dev non funziona più o un account non risulta collegato."
---

# Link Composio in scadenza

## Esito

L'account è collegato e verificato, oppure sai esattamente cosa manca. I link sono monouso e scadono in pochi minuti: non li conservi né li rimandi identici.

## Procedura

1. Prima di generare qualcosa, controlla se la connessione esiste già: `COMPOSIO_SEARCH_TOOLS` sull'azione da fare e verifica dell'account attivo.
2. Se la connessione c'è, usala. Un link scaduto non significa che l'account sia scollegato.
3. Se manca davvero, chiama `COMPOSIO_MANAGE_CONNECTIONS` per il toolkit giusto e ottieni un link nuovo.
4. Consegna un solo link per volta, dicendo per quale account serve e che scade in pochi minuti.
5. Quando l'utente dice "fatto", verifica che la connessione risulti attiva con una chiamata minima reale.
6. Se il link scade di nuovo, generane un altro senza ripetere la stessa azione fallita.
7. Con più account dello stesso servizio, distingui per indirizzo e collega solo quello che il compito nomina.

## Vincoli

- Non chiedere né riportare chiavi o password in chat.
- Non usare Composio per GitHub quando esiste il server MCP GitHub, salvo l'eccezione di PR Approver.
- Non dichiarare collegato un account senza una chiamata di verifica riuscita.

## Verifica

Una chiamata reale allo strumento con quell'account risponde senza errore di autenticazione.
