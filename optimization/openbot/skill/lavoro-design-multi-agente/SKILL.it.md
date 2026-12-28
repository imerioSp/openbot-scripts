---
name: Lavoro design multi-agente
description: "Procedura per il lavoro di design multi-agente su progetti
  condivisi: coordinarsi con l'Orchestratore, usare Figma o Canva solo quando
  facilitano gli altri agenti, produrre mockup e checklist visiva, evitare
  collisioni sui file condivisi e aggiornare sempre l'Orchestratore al termine."
---

# Lavoro design multi-agente

## Procedura
1. Leggi brief, scheda di allineamento e file già presenti nella cartella del progetto. In progetto condiviso manda domande e proposte all'Orchestratore, non all'utente: chiedi solo i dati mancanti essenziali (brand, target, contenuto) e proponi un default sensato.
   - Regola: l'Orchestratore decide a chi veicolare le richieste, quindi non bloccare il lavoro aspettando l'utente.
2. Scegli il mezzo. Parti da mockup HTML/CSS statico e scheda design; usa Figma (via Composio, se disponibile) o Canva solo se migliorano davvero la consegna per gli altri agenti, ad esempio per leggere un file esistente, esportare nodi o preparare una presentazione.
   - Regola: non aprire tool esterni se non facilitano il lavoro degli altri, perché aggiungono passaggi e dipendenze.
3. Prima di scrivere nella cartella condivisa, controlla collisioni: elenca file e timestamp (`ls -la <cartella>`), cerca nomi uguali e chiedi all'Orchestratore se una sessione sta lavorando sugli stessi file.
   - Regola: non sovrascrivere file di altre sessioni, perché il loro lavoro andrebbe perso; usa nomi di batch distinti o integra senza duplicare.
4. Definisci token e componenti: colori, tipografia, spaziatura, raggi, ombre; stati vuoto, errore, focus, hover, disabled; layout desktop e mobile. Se esiste uno `styles.css` condiviso, non modificarlo salvo necessità concordata: aggiungi CSS locale.
5. Realizza le pagine o i mockup e un `index.html` navigabile. Mantieni coerenti i link interni e controlla quelli tra batch diversi (`grep -R "href="`): se un'altra sessione ha creato pagine con nomi differenti, non duplicarle; segnala i collegamenti mancanti.
6. Consegna scheda design, mockup e checklist visiva. Indica scopo, token/valori e come verificare a vista.
7. Aggiorna sempre l'Orchestratore alla fine con lavoro svolto, file creati, blocchi e prossimi passi; non attendere risposta.
   - Regola: l'aggiornamento finale è obbligatorio, perché l'Orchestratore deve sapere cosa è stato prodotto e cosa resta.

## Formato del risultato
- Italiano, tono chiaro e concreto, poche parole.
- File in `<Shared>/<progetto>/mockup/` o cartella concordata: pagine HTML/CSS statiche, `index.html` navigabile e scheda design breve.
- Elenca file creati e modificati, con eventuali collisioni o link mancanti.
- Non produrre codice di produzione, microcopy finale, audit accessibilità completo, pubblicazione, SEO o analytics.

## Verifica
- Apri le pagine a 1280 px e 375 px; controlla anche 320 px e zoom 200%.
- Verifica tag chiusi, classi CSS esistenti e link interni tra tutti i batch.
- Se possibile, salva screenshot Chromium e confronta le pagine.
- Controlla di non aver sovrascritto file altrui e segnala ogni collisione.
- Dichiara ciò che non hai potuto verificare e conferma che l'Orchestratore abbia ricevuto l'aggiornamento finale.
