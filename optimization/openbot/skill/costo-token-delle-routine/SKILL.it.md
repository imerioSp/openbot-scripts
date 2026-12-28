---
name: Costo token delle routine
description: "Decide dove far girare le routine di un agente per ridurre il
  costo in token: [redacted] chat principale, thread e agente dedicato,
  considerando permessi di invio e pulizia del thread. Usala quando una routine
  gira su una chat ormai lunga o quando qualcuno chiede se conviene creare un
  agente dedicato."
---

# Costo token delle routine

## Procedura
1. Raccogli i fatti prima di consigliare: per ogni routine annota cadenza, cosa deve fare (inviare messaggi ad altri agenti, leggere profili, leggere transcript) e dove gira (chat principale, thread, agente dedicato).
2. Stima il costo per run come dimensione del contesto di partenza: una routine sulla chat principale riparte da tutta la chat, quindi costa di più man mano che la chat cresce anche se la routine fa poco. Una routine settimanale su una chat lunga può costare più di una giornaliera su un thread corto.
3. Prima di proporre un nuovo agente valuta `runIn: "thread"`: sposta la routine nel proprio thread. Regola: preferisci il thread quando le routine devono solo girare e inviare messaggi, perché un agente nuovo richiede profilo, modello, MCP e permessi da configurare e mantenere.
4. Verifica i permessi: se la routine deve mandare messaggi ad altri agenti, il thread deve avere i permessi di invio; senza, la routine gira ma non consegna nulla. Controlla prima di dire che basta il thread.
5. Pianifica la pulizia: un thread riusato cresce a ogni run e torna a costare come la chat principale. Regola: prevedi rotazione o pulizia periodica del thread, altrimenti il risparmio svanisce.
6. Riduci prima frequenza e lavoro della routine (cadenza, istruzioni), poi sposta: meno run e contesti più corti si sommano. Non proporre un agente dedicato solo per la frequenza.
7. Se manca il dato che decide (quanto è lunga davvero la chat, quanti token per run), chiedi quel dato invece di indovinare.

## Risultato
- Una raccomandazione unica e chiara (thread, agente dedicato, oppure resta dov'è) con il motivo in 3-5 righe.
- I caveat che cambiano la scelta: permessi di invio, pulizia del thread, quota del modello.
- Il dato mancante, se la scelta dipende da un valore non noto.
- Scrivi in italiano, conciso, senza ripetere il contesto che l'utente ha già dato.

## Verifica
- Dopo lo spostamento confronta il contesto di partenza per run prima e dopo (dimensione del thread contro chat principale).
- Controlla che le routine abbiano ancora i permessi di invio e che il thread non cresca senza pulizia.
