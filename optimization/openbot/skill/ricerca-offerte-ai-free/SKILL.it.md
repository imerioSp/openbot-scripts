---
name: Ricerca offerte AI free
description: Cerca periodicamente promozioni, free tier e codici per modelli AI
  (ragionamento, coding, video, immagini) su fonti ufficiali, Reddit e
  connettori MCP, verifica i prezzi e valuta se aggiornare i provider degli
  agenti. Usala quando devi eseguire la routine di ricerca offerte o sostituire
  un modello in errore.
---

# Procedura

1. **Imposta la ricerca.** Cerca offerte attive per modelli AI gratuiti utili ad agenti (ragionamento, coding, visione, immagini, video) su fonti ufficiali, Reddit e connettori MCP disponibili (cataloghi di modelli, aggregatori, piattaforme di integrazione). Usa prima il catalogo mnfst/awesome-free-llm-apis (webfetch su https://raw.githubusercontent.com/mnfst/awesome-free-llm-apis/main/README.md): elenchi provider free permanenti, limiti RPM/RPD/TPD e Base URL, per verificare presenza e lista di modelli free. Poi ricerca web e connettori per offerte più recenti; apri il browser solo se il connettore non basta. Regola: tratta Reddit come indizio e non come prova, perché le offerte cambiano e i post invecchiano.

2. **Raccogli per ogni candidato** provider, modelli inclusi, limiti e quota, reset, requisiti di account (età, carta, verifica), chi eroga il free tier, scadenza o trial, compatibilità API e tipo di utilizzo consentito. Apri sempre la pagina ufficiale del prezzo/free tier e la documentazione. Regola: verifica il prezzo sulla pagina ufficiale e non fidarti del solo tier `free`, perché può essere ritirato o mostrare un listino a consumo.

3. **Classifica l'offerta**: free reale, trial, piano che richiede carta, sconto una tantum o abbonamento. Distingui ciò che è utilizzabile via API dagli abbonamenti pensati per persone. Regola: scarta o segna come escluso ciò che non è un'API per agenti, perché non è integrabile.

4. **Valuta idoneità**: affidabilità del provider, stabilità della quota, privacy (terze parti), latenza, qualità per ragionamento/coding/visione/immagini/video e costo di configurazione. Assegna un ruolo: primario, fallback o pool aggiuntivo. Regola: senza una prova reale, proponi un'offerta come fallback e non come primario, perché la stabilità non è garantita.

5. **Controlla lo stato attuale** prima di cambiare: provider e modelli configurati, chiavi presenti (senza leggerne il valore), errori recenti. Se un modello in uso dà rate limit, overload o credit exhausted, passa al fallback corrente e riporta la sostituzione. Regola: `model unavailable` indica spesso chiave o provider, non il modello, quindi controlla entrambi.

6. **Chiedi l'ok prima di toccare account o chiavi.** Non creare account, non incollare chiavi in chat, usa il modulo sicuro. Se manca una chiave, spiega come ottenerla e fermati. Regola: proponi account o chiavi solo con l'ok esplicito dell'utente, perché sono azioni sue.

7. **Applica solo ciò che è approvato**: aggiorna la configurazione di provider e modelli degli agenti con lo strumento di configurazione disponibile, poi fai una chiamata breve di prova. Se il modello può bloccare i turni lunghi, usalo solo per task brevi e isolati e salva i risultati parziali su file a ogni passo. Regola: se un turno si blocca, non ripetere la stessa richiesta nella stessa sessione; apri una nuova sessione o passa a un free funzionante, perché il contesto bloccato non si sblocca da solo.

8. **Chiudi il giro**: se non c'è nulla di nuovo e nessun errore, non fare altro; altrimenti riporta in un solo messaggio offerte, valutazione, azioni e blocchi.

# Come vuole il risultato

- Risposta concisa in italiano, con una tabella: offerta, cosa dà, agenti/utente, fonte.
- Solo offerte verificate: distingui chiaramente free reale, trial e piani che richiedono carta; indica cosa non è stato verificato.
- Per ogni azione: cosa è stato fatto, cosa attende l'ok, quale chiave o account serve (mai il valore della chiave).
- Se c'è stata una sostituzione per errore, indica modello sostituito e fallback usato.
- Un solo messaggio; niente rumore se non ci sono novità.

# Come controllare

- Ogni offerta ha un URL ufficiale e il prezzo è stato letto lì.
- La classificazione (free/trial/carta/abbonamento) è esplicita.
- Nessuna configurazione è cambiata senza ok; nessuna chiave compare in chat.
- Se un turno lungo è stato interrotto, esistono file parziali e una nuova sessione o un fallback è stato usato.
- Se non ci sono novità o errori, la risposta finale è `nessuna azione`.
