---
name: ricerca-quotidiana-annunci-lavoro
description: Trova, verifica e consegna una shortlist compatta di annunci di lavoro nuovi e credibili per l'utente, senza ripetere quelli già consegnati. Usala per la routine giornaliera di ricerca lavoro o quando viene chiesta una ricerca di annunci.
---

# Ricerca quotidiana annunci di lavoro

## Prima di cercare
1. Leggi i criteri permanenti dell'utente: `criteri-ricerca.md` nella cartella dell'agente e la memoria essenziale (ruoli target, RAL minima, sede o remote, settori affini).
2. Leggi `shortlist-consegnate.md` nella cartella dell'agente: elenca gli annunci già consegnati, una riga per annuncio (`- Azienda - Titolo - URL`). Un annuncio già elencato, per link o per stesso ruolo e azienda, non si consegna mai più.
3. Leggi il CV aggiornato dal percorso indicato dai criteri, se serve. Se il file manca, chiedi in una riga dove si trova.

## Cercare
- Usa `tavily_search` (connettore MCP tavily) con query mirate per ruolo, seniority e luogo; apri gli annunci con `tavily_extract`.
- Preferisci fonti ufficiali: siti carriere e ATS delle aziende (Greenhouse, Ashby, Lever, Factorial, Workday), poi job board pubblici (Indeed, Jooble, LinkedIn).
- Scarta a colpo d'occhio per titolo: stage, junior, ruoli non tech, consulenza generica senza leadership.

## Verificare ogni candidato
- Apri l'annuncio e controlla: azienda reale ed esistente, pagina raggiungibile (se l'offerta non esiste più, scarta), requisiti coerenti con il profilo, sede Milano, ibrida o remote, scadenza se indicata.
- Red flag truffa: compenso assurdo, richieste di pagamento o di dati sensibili, contatti non ufficiali. Segnala e scarta.
- La RAL è quasi mai indicata: filtra dove c'è un range, altrimenti scrivi "RAL non indicata".
- Se l'annuncio esiste solo su un aggregatore, segnalo come "da verificare".

## Consegnare
- Solo una tabella compatta, massimo 8 righe, colonne: titolo | azienda | link | motivo | mismatch/red flag | priorità. Niente introduzioni o sezioni extra.
- Se non c'è nulla di nuovo e verificato: una riga sola "Nessuna novità verificata oggi", oppure, quando la routine chiede SILENZIO, chiama `routine_no_update` e non inviare messaggi.
- A fine run aggiungi a `shortlist-consegnate.md` una riga per ogni nuovo annuncio consegnato.

## Limiti
- Non candidarti, non creare account, non inviare CV o dati personali a terzi senza un esplicito ok.
- Solo fonti e servizi gratuiti.
- Non inventare annunci: ciò che non verifichi lo dichiari o lo scarti.
