---
name: Giro di stato e assegnazione dei buchi
description: "Esegue un giro di stato su un progetto o canale: raccogli lo stato da tutte le fonti in sola lettura, deduplica, assegna solo i buchi reali con un messaggio completo per bot, aggiorna il documento di stato solo se cambia qualcosa e riporta solo novità; se non c'è nulla di nuovo, non inviare messaggi. Usalo per giri di stato ricorrenti (giornalieri o a richiesta) su qualunque progetto."
---

# Giro di stato e assegnazione dei buchi

Procedura generica per un giro di stato ricorrente: capire dove è il lavoro, cosa manca e chi lo prende, senza duplicare ciò che è già coperto.

## Quando usarla

- Routine o workflow di stato giornaliero su un progetto o canale.
- Richiesta esplicita di "stato del progetto" o "chi ha cosa".
- Dopo un audit che ha rilevato punti aperti senza proprietario.

## Passi

1. **Raccogli lo stato (sola lettura).** Leggi le fonti utili del progetto: documento di stato, cronologia del canale, tracker (issue/ ticket), PR del repo. Non aprire la stessa fonte due volte; per fonti lunghe usa estrazione mirata (una pagina per volta, niente re-fetch). Non scrivere nulla in questa fase.
2. **Elenca i punti aperti.** Per ogni punto: descrizione breve, proprietario (se ce n'è uno), stato (aperto, in corso, in attesa, bloccato). Nessuna inferenza non verificata: se un dato manca, segnalo come dato mancante.
3. **Deduplica.** Scarta un punto se:
   - ha già un proprietario e nessun blocco che richieda una nuova assegnazione;
   - è già coperto da un messaggio recente nel canale o da un giro precedente;
   - è già registrato nel documento di stato con stato aggiornato.
   Il criterio è "evita messaggi ripetuti", non "elimina il lavoro".
4. **Assegna solo i buchi reali.** Per ogni buco, un solo messaggio al bot giusto per area di competenza (usa `openbot.list_agents` / il contesto del canale per la scelta, mai per nome a caso). Il messaggio sta in piedi da solo: obiettivo, contesto necessario, cosa già provato, cosa NON fare, com'è fatto il risultato finito. Priorità false salvo attese, niente catene, niente conferme o ringraziamenti.
5. **Aggiorna il documento di stato** con una riga datata solo se il giro cambia qualcosa (nuovo assegnatario, stato cambiato, nuovo buco). Se non cambia nulla, non toccarlo.
6. **Riepilogo breve.** Un solo riepilogo sintetico: solo novità e solo ciò che aspetta l'utente/decisione umana. Se non c'è nulla di nuovo: nessun messaggio, nessun riepilogo, silenzio. "Nessuna attività" è un esito valido: non inventare problemi per completezza.

## Vincoli

- Mai spese, invii a persone esterne o azioni irreversibili: le decisioni operative le prende l'agente che fa il giro; restano all'utente solo spese e pagamenti.
- Niente segreti nel messaggio o nelle note; niente modifica al repo non richiesto; niente creazione di agenti.
- Ogni messaggio di assegnazione è autonomo: il destinatario non vede la tua chat né la memoria.
- Non riassegnare un lavoro già avviato se non è bloccato.

## Verifica del successo

- Ogni buco ha al massimo un assegnatario e un messaggio; nessun bot ha ricevuto lo stesso punto due volte in un giorno.
- Il documento di stato (se aggiornato) ha una riga datata coerente con gli assegnamenti fatti.
- Il riepilogo (se presente) contiene solo novità; se il giro è vuoto, non è stato inviato nulla.