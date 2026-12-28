---
name: notion-reordinamento
description: "Workflow per riordinare e organizzare pagine e database su Notion: inventario, diagnostiche, backup pre-riordino, creazione di hub e sottopagine, rinomina con update_properties, aggiornamento indici. Usalo quando l'utente vuole pulire/riordinare un workspace Notion o quando emerge uno spreco di struttura (pagine duplicate, troppo lunghe, orfane)."
---

# Notion riordinamento

## Obiettivo
Rendere leggibile un workspace Notion senza perdere o duplicare contenuto, restando dentro l'elenco di permessi concessi dall'utente. Il riordino deve essere sempre reversibile o comunque proteggeibile con un backup.

## Workflow

1. **Inventario**
   - Cerca pagine e database: `notion-search` con query generiche (`progetto`, `app`, `bot`, `analisi`, ecc.).
   - Fetch ogni pagina una sola volta e salva titolo, sezioni e lunghezza (contare parole).
   - Non aprire la stessa pagina più di una volta.
   - Classifica: database, pagine top-level, sottopagine.

2. **Diagnosi**
   - Duplicate o contenuto sovrapponibile (es. pagina principale con analisi superata + storico separato).
   - Gruppi simili da accorpare sotto un hub.
   - Pagine troppo lunghe: soglia ~8-10 sezioni o ~1500 parole.
   - Pagine orfane senza collegamenti.

3. **Backup pre-riordino**
   - Prima di ogni "spoke" (spezzamento o riorganizzazione), crea una sottopagina `Backup pre-riordino` con il contenuto originale completo.
   - Copia il contenuto pulito: il `text` del fetch include un wrapper `<page ...>...</page>`; rimuovi wrapper, `<properties>`, `<iconMetadata>`, `<ancestor-path>` prima di salvare.

4. **Creare hub e sottopagine**
   - Hub: sezioni fisse Obiettivo, Stato, Decisioni, Indice, Link.
   - Indice: link alle sottopagine (menzioni native Notion, non markdown grezzi).
   - Sottopagine: contenuto delle sezioni corrispondenti + sezione "Documenti collegati" che punta all'hub.
   - Non cancellare nulla: la pagina originale resta come "originale" o come backup.

5. **Rinominare**
   - Usa `notion-update-page` con `command: "update_properties"` e `properties: { title: "Nuovo titolo" }`.
   - Non usare `replace_content` con `allow_deleting_content: true` (cancella contenuto).
   - La rinomina è reversibile (si rimette il titolo vecchio).

6. **Aggiornare indici**
   - Le menzioni native Notion risolvono il titolo aggiornato automaticamente: verifica prima di fare update_content.
   - Se il testo visibile del link è vecchio, usa `update_content` con `old_str`/`new_str` minimali che matchano una sola volta.
   - Mai `replace_content` senza conferma.

## Vincoli comuni
- Mai cancellare, unire o archiviare senza esplicito ok dell'utente.
- Non toccare database senza necessità e senza ok.
- Nessuna spesa, nessun invio, nessuna modifica a Linear/GitHub senza permesso.
- Se una operazione richiede `allow_deleting_content: true`, saltala e segnalala nel report.
- Limite: non passare oltre il perimetro dell'utente.

## Verifica
- Ri-fetch le pagine modificate e conferma titolo, contenuto e link.
- Confronta backup e contenuti originale/dopo.
- Riporta: pagine create/modificate (titolo + URL), saltate con motivo, punti che richiedono ok.
