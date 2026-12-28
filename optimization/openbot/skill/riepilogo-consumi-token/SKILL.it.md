---
name: Riepilogo consumi token
description: Prepara il riepilogo giornaliero dei consumi token e dei costi
  stimati per bot e modello, con confronto al giorno precedente, e lo pubblica
  in chat e su Telegram. Usalo quando viene chiesto il riepilogo consumi della
  giornata (00:00-24:00 Europe/Rome).
---

# Riepilogo consumi token

## Procedura
1. **Chiedi i dati a OptimizerBot con un solo messaggio.** Richiedi i consumi della giornata 00:00-24:00 Europe/Rome usando il tool di invio messaggi con `expectsReply: true`, e chiedi in un colpo: token per bot e modello, costi stimati del giorno, totali di ieri per il confronto. Un solo messaggio, perché ogni catena tra bot consuma token e rende il riepilogo meno leggibile.
2. **Attendi la risposta.** Non inviare solleciti né messaggi di conferma o ringraziamento: i dati tornano come risposta del bot.
3. **Decidi se ci sono dati.** Se la risposta è vuota o non contiene consumi, pubblica in chat una sola riga che lo dice e fermati qui, senza inviare nulla su Telegram.
4. **Pubblica il riepilogo in chat, in italiano.** Includi: token per bot e per modello, totale token (input/output), costo stimato in USD ed EUR, confronto col giorno precedente (variazione percentuale). Metti i bot in tabella e i totali in righe evidenziate.
5. **Esplicita i costi.** Indica quali bot/modelli sono a pagamento e con quale costo; precisa che i modelli free valgono $0, altrimenti il totale sembra non tornare.
6. **Invia lo stesso testo su Telegram.** Usa il tool Composio `TELEGRAM_SEND_MESSAGE` (non il browser) con il chat_id salvato in memoria con etichetta dedicata al destinatario. Se quella memoria non esiste, salta il passo senza errore e lascia solo il messaggio in chat.
7. **Segnala le anomalie.** Se una routine programmata non è partita all'orario previsto, dillo nel riepilogo e suggerisci di controllare che OpenBot resti in esecuzione nella fascia serale o di spostare l'orario.

## Come deve apparire il risultato
- Titolo con la data del riepilogo.
- Tabella `Bot | Modello | Token` ordinata per token decrescenti.
- Riga totale con token, costo USD ed EUR.
- Riga di confronto con il giorno prima: token e variazione percentuale.
- Nota breve su dove sono i costi e su eventuali anomalie.

## Verifica
- La somma dei token per bot coincide col totale dichiarato.
- Il costo in EUR usa il cambio del giorno e resta coerente con quello in USD.
- La variazione percentuale corrisponde ai totali di oggi e di ieri.
- Se Telegram non è stato inviato (memoria assente o errore), dichiaralo esplicitamente in chat.
