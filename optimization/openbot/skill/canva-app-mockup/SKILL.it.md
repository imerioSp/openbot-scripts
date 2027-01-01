---
name: canva-app-mockup
description: "Procedura per generare un mockup di app mobile con Canva a partire da un brief di design: scegliere il formato, descrivere view, token, componenti e stati, generare il design, attendere il completamento del job, leggere il contenuto e condividere i link di visualizzazione e modifica. Include confronto con un mockup HTML esistente e selezione dell'opzione da applicare."
---

# Canva per mockup app mobile (Washi & Sumi)

## Scopo
Generare un mockup visuale di un'app mobile con Canva, partendo da un brief di design, e metterlo a confronto con un mockup HTML esistente così l'utente può scegliere quale applicare.

## Quando usarlo
Quando l'utente chiede di usare Canva per il redesign di una web app e vuole vedere entrambe le opzioni (Canva + mockup esistente) prima di decidere.

## Passi

1. Raccogli il brief: view dell'app, direzione visiva, token colore, layout, componenti, stati, lingue, vincoli (nessun tracker/ads, nessun asset esterno).

2. Chiama create-design con brief (descrizione completa in italiano, comprese view, elementi per schermo, palette, font, requisiti accessibilita: target >=44px, contrasto AA/AAA, mai solo colore), format (es. Mobile App o lascia che Canva scelga), user_intent (breve descrizione dello scopo).

3. Attendi il completamento: usa get-create-design-async-job con job_id e continuation_token, rispettando polling_policy.wait_seconds tra una chiamata e l'altra.

4. Leggi il design: read-design con design_id per ottenere metadati, pagine e contenuto.

5. Esporta se necessario: export-design per immagine/PDF se l'utente vuole un file scaricabile.

6. Confronta con l'opzione esistente (es. mockup HTML in /data/OpenBot/Shared/): tabella con formato, view, interattivita, navigazione, verifica a vista, handoff a FrontendBot.

7. Chiedi all'utente di scegliere: non applicare nulla finché non sceglie. Quando sceglie Canva, salva la scelta come skill per il futuro e condividi i link.

## Risultato atteso
- Link di visualizzazione e modifica del design Canva
- Confronto con l'alternativa
- Skill salvata per riuso futuro

## Esempio concreto (il progetto)
- Brief: 9 pagine 1080x1920, Home, Livelli, Gioco, Impostazioni, drawer, hint sheet, fine livello, IT/EN
- Palette: chiaro #f6f1e7 carta, scuro #141619 grafite, alto contrasto #fff/#000, accent #9e2b25
- Stati cella: vuota, segnata, nera, errore, focus, hover, disattiva
- Vincoli: nessun tracker, nessuna pubblicita, nessun asset esterno, cambio lingua immediato
- Risultato: design DAHe8yyr05Y, https://canva.link/dz3rbzazub4wtuc, https://www.canva.com/d/B7X_HBuNdssUF69

## Note
- Canva usa crediti dell'utente: prima di generare immagini/video/audio leggi il prezzo e chiedi conferma. Questo caso era testo/layout, nessun costo generativo.
- Il design Canva è editabile ma statico: per l'implementazione produzione va esportato o ricreato in codice da FrontendBot.