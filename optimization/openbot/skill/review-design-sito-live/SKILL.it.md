---
name: review-design-sito-live
description: Review periodica di design e UX visiva su un sito live, con deduplicazione su Linear e issue dettagliate (dove, criterio, evidenza, impatto, fix, verifica). Usala per le review ricorrenti di il progetto o di un altro sito quando la richiesta è "review design" senza modifiche né deploy.
example-prompt: "Review periodica di design di il progetto: cerca in Linear se il problema esiste già, altrimenti apri una issue dettagliata."
---

# Review design di un sito live

Obiettivo: trovare problemi reali di design/UX visiva su un sito pubblicato e tracciarli senza duplicati, senza toccare il sito.

## Vincoli
- Sola lettura sul sito: nessuna modifica, nessun deploy, nessuna spesa, nessuna raccolta dati.
- Non aprire issue duplicate: prima cerca sempre in Linear.
- Non chiudere issue esistenti; non assegnare stati o assegnatari se non richiesto.
- Se serve una decisione del proprietario (l'utente), scrivila e fermati.

## Passi
1. Apri il sito live e controlla le pagine principali: home, hub/liste, calendario, scheda di dettaglio, form e pagine di servizio (segnala, avvisi). Se utile, apri anche la preview (es. `*.pages.dev`) per capire se il problema è solo del live.
2. Per ogni pagina guarda, in ordine:
   - date e orari: formato coerente, non ambiguo, non passato spacciato per "prossimo";
   - gerarchia e azioni: CTA chiaro, nessun pulsante attivo accanto a un dato "non disponibile";
   - stati: vuoto, errore, disabilitato, focus, hover, dark mode;
   - gerarchia visiva e colori: contrasto, tipi che usano colori semantici sbagliati;
   - link e breadcrumb: destinazione coerente con l'etichetta.
3. Distingui un problema di design da un problema di dati/deploy: se il sito mostra dati vecchi, verifica se dipende dalla pubblicazione e rimanda alla issue esistente invece di aprirne una nuova di design.
4. Cerca in Linear (progetto del sito, es. il progetto) per parole chiave del problema, anche con sinonimi; controlla titoli e descrizioni delle issue aperte e chiuse di recente.
5. Per ogni problema nuovo apri una issue con: dove (pagina e punto), criterio, evidenza (testo/misura osservata), impatto, fix suggerito (token, valori, layout, stati), verifica (come controllare a vista). Un problema per issue.
6. Chiudi con un riepilogo breve: issue aperte con titolo e un numero, altri rilievi già noti, cosa non hai potuto verificare e perché.

## Verifica
- Ogni issue nuova ha evidenza concreta e non ripete una esistente.
- Il sito non è stato modificato.
- Il riepilogo elenca anche ciò che non è stato verificato (es. resa a 390/1280 px o dark mode se mancano strumenti di screenshot).
