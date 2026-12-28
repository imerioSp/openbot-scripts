---
name: Creazione canali OpenBot
description: Crea i canali OpenBot solo quando servono davvero e solo da un
  messaggio diretto di una persona in chat; finché non sono necessari usa thread
  dedicati per bot come equivalente operativo.
---

# Creazione canali OpenBot

1. **Valuta se il canale serve davvero.** Se il lavoro si copre con thread dedicati, aprilo come thread dedicato a ciascun bot richiesto, un messaggio per bot: è l'equivalente operativo del canale. Solo se il canale è davvero necessario (es. follow-up continuativo su un'idea) si crea il canale nativo.
   - Pitfall: non aprire canali per giri che i thread già coprono — lo scopo viene comunque raggiunto e il canale resta un costo.
2. **La creazione parte solo da un messaggio di una persona** nella chat OpenBot o in un thread aperto da lei. Se il giro è partito dai messaggi dei bot e la creazione si blocca, **non ritentare nello stesso turno**: il blocco si ripete identico a ogni tentativo. Chiedi invece all'utente di mandare la richiesta come nuovo messaggio diretto (es. «apri i canali…»).
   - Pitfall: ritentare nello stesso turno fallisce due volte con lo stesso errore e blocca il lavoro; la richiesta deve ripartire da un messaggio umano.
3. **Appena arriva il messaggio diretto**, crea i canali richiesti: membri indicati più te come lead, icona e hue distinti per canale, uno per idea/attività.
4. **Scrivi nelle istruzioni di ogni canale lo stato completo del round**: parti già consegnate con i file, verdetti e vincoli (italiano, fuso Europe/Rome, zero spese, niente codice/repo/pubblicazione senza ok di l'utente, connettori prima del browser). Motivo: ogni membro che entra trova il quadro senza dover rileggere la chat.
5. **Un solo messaggio per bot**, senza ripetere ciò che un altro ha detto; passaggi raggruppati a fine lavoro. Nei brief indica il diff o il file preciso, mai «leggi tutta la cartella».
6. **Chiamata tool corretta**: `openbot.send_message` è un tool Code Mode — invocalo dentro execute come `tools.openbot.send_message(input)`; `expectsReply` deve essere un booleano.
   - Pitfall: chiamarlo direttamente come tool fallisce con errore di repair e argomenti non validi.

## Risultato atteso e verifica

L'utente vuole i canali aperti con i membri richiesti e il quadro completo nelle istruzioni, pronti per i follow-up senza duplicare le parti già consegnate.

Verifica: ID e membri dei canali corretti (te come lead), istruzioni leggibili senza rileggere la chat, scopo del canale esplicito, nessuna spesa e nessun codice/repo/pubblicazione toccati senza ok.
