---
name: Verifica mercatini
description: Verifica e integra elenchi di mercatini dell'usato e vintage nel database MercatinoVintage. Usalo quando l'utente incolla mercatini e chiede se sono già nel database, se si possono integrare o se vanno scartati.
---

# Verifica mercatini

## Esito atteso

Per ogni mercatino dell'elenco: esplicito se è già nel database, se è nuovo verificato, o perché va scartato. Solo record verificati entrano nel database; un mercatino non confermato non si presenta come certo.

## Flusso

1. **Controlla le regole e lo schema.** Leggi `/data/OpenBot/Shared/MercatinoVintage-schema-record-checklist-verifica.md` e il contratto v2 `/data/OpenBot/Shared/MercatinoVintage-contratto-v2-italia-2026-12-14.md`. Conferma la struttura del database in `/data/OpenBot/Shared/MercatinoVintage-raccolta/`: `record/` (un JSON per mercatino), `giri/` (esito di ogni giro), `export/`, `stato.json`, `CHANGELOG.md`.
2. **Normalizza l'elenco.** Per ogni mercatino ricava nome, comune e provincia (se assenti, segnalalo), data o ricorrenza, orari, indirizzo/area e fonte dichiarata. Non indovinare campi mancanti.
3. **Confronta con il database.** Abbina per nome + comune/provincia, non solo per nome. Per i match esistenti confronta data, luogo, orario, fonte e stato; segnala discrepanze e conflitti senza sovrascrivere cose giuste. Per i nuovi, verifica su fonte primaria (comune, Pro Loco, organizzatore) le tre cose: data, luogo, orario. Solo social o aggregatore: `non_confermato`. Conflitto tra fonti: `da_riconfermare`. Un record senza verifica resta `non_confermato` e non si pubblica.
4. **Scrivi i record.** Schema v2, un JSON per mercatino nuovo o aggiornato in `record/`, voce in `giri/` per l'esito del giro, voce in `storia` per ogni modifica (chi, quando, cosa) e riga in `CHANGELOG.md`. Se non è nuovo, aggiorna solo ciò che la verifica giustifica.
5. **Chiudi con la sintesi.** Trovati, verificati, scartati e perché; nuovi record aggiunti; discrepanze aperte; campi non controllati. Dì chiaramente cosa non hai potuto verificare.

## Vincoli

- Non pubblicare, modificare il sito, contattare organizzatori o terzi, iscriverti a moduli, spendere o comprare.
- Non fare scraping aggressivo né aggirare blocchi o captcha: fermati e segnala.
- Prima della provincia nuova, segui l'ordine delle province in `/data/OpenBot/Shared/MercatinoVintage-slice0/sito/src/lib/regioni.ts`, una provincia per giro.
- Ricontrolla entro 7 giorni e 48 ore prima dell'evento, come da regole di verifica.

## Verifica di successo

Rileggi i file scritti, valida lo schema v2 dei nuovi record, conta i record prima e dopo e confronta la sintesi con le righe del CHANGELOG. Se un file non torna, correggilo prima di consegnare.