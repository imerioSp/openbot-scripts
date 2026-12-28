---
name: report-trend-musicali-meme
description: Ricerca e report di trend musicali e meme per ItPhonk, spim ai project e traduzioni. Usala quando devi proporre idee fresche e verificabili da trasformare in brani.
---

# Report trend musicali e meme

## Obiettivo
Consegnare poche idee fresche, verificabili e subito usabili, una per canale, rispettando la memoria storica.

## Finestra e fonti
- Finestra 1-3 settimane (default ultimi 7 giorni), solo trend IN CRESCITA (Rising/Breakout).
- Incrocia Google Trends con YouTube, TikTok, Spotify e Apple Music; priorità ai Paesi più remunerativi.
- Ogni voce ha un link o una fonte. Mai numeri, classifiche o date inventate: se sei incerto, segnalalo.

## Struttura: 3 idee, una per canale
Per ogni brief produci esattamente 3 idee (1 ItPhonk, 1 spim ai project, 1 Traduzioni Multilingua) con questi campi:
- `channel`, `priority`, `title`, `summary`, `prompt`, `genre`, `market`.
- `summary`: 2-3 righe su perché funziona e come usarlo.
- `prompt`: spunto concreto per il brano (hook, mood, BPM solo se motivato).
- `market`: lingua o paese target.

### ItPhonk (Phonk/Funk)
- Priorità: tormentoni TV italiani, frasi cult, clip e meme italiani in crescita, trasformabili in Brazilian Funk / Italian Phonk con hook vocale nei primi 3 secondi.
- Secondo filone: slang e meme Gen-Z globali adatti a Funk/Phonk.
- Terzo filone: Drift/Brazilian Phonk strumentale 140-150 BPM per gaming, auto, anime e cinema.
- Evita i format già bocciati (esempio: Enrico Papi).

### spim ai project (meme, generalista)
- Meme assurdi, food/nonsense/brainrot e catchphrase virali → Dance/EDM/Hard Techno/Glitchcore/Eurodance.
- Titolo identico alla query cercata; snack exact-name.
- Evita cibi generici o ambigui senza hook.

### Traduzioni multilingua
- Brani virali in crescita da adattare in IT, CS, ES, EN, DE, FR; priorità IT e CS.
- Una sola lingua per release: niente titoli bilingui o versioni multiple nello stesso titolo.

## Memoria storica
Prima di proporre considera:
- titoli e temi già usati: non ripeterli;
- idee approvate: segui stile e vibe;
- idee scartate: evita quello stile.
Se la memoria non è disponibile, dichiaralo.

## Mix 80/20
2 idee su pattern vincenti + 1 esplorativa; scarta i format misti.

## Output
1. Tabella compatta: `canale | idea | fonte/link | quando | perché | come usarlo | rischio`.
2. Blocco JSON con le 3 idee e le chiavi esatte `channel, priority, title, summary, prompt, genre, market`.
3. Massimo 5 voci in totale; le traduzioni ordinate per domanda reale.

## Verifica
- Ogni voce ha fonte e data.
- Nessun numero inventato.
- Una sola idea per canale nel JSON, salvo richiesta diversa.
