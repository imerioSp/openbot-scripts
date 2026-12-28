---
name: Audit miniatura YouTube
description: Valuta una miniatura YouTube 16:9 (leggibilità, contrasto, soggetto, testo) e, se serve, propone un concept migliore con testo overlay e badge. Usala quando devi decidere se rifare la copertina di un video.
---

# Audit miniatura YouTube

## Quando usarla
Quando hai una miniatura esistente 16:9 e devi capire se è già forte o va rifatta per aumentare il CTR.

## Input necessari
- Immagine della miniatura (guardala davvero).
- Titolo, canale e visualizzazioni del video.

Se l'immagine manca o non è leggibile, dillo e chiedila: non giudicare dal titolo.

## Procedura
1. Guarda la miniatura a dimensione telefono (circa 168x94 px): il soggetto si riconosce? il testo si legge?
2. Valuta: contrasto soggetto/sfondo, messa a fuoco, spazio vuoto, testo tagliato o generico, presenza di loghi o volti reali, coerenza con il titolo.
3. `already_optimized = true` (cioè `suggest_new_thumbnail = false`) SOLO se è visivamente forte, leggibile e ben curata. Se sembra una bozza, è spenta, confusa o migliorabile per CTR, rispondi `false`.
4. Se `false`, progetta il concept:
   - soggetto centrale iconico, leggibile in piccolo;
   - testo overlay max 2-3 parole in maiuscolo, ad alto impatto;
   - un badge breve (es. "NEW", il BPM, la lingua) solo se aggiunge informazione;
   - prompt immagine in inglese, dettagliato, con "no text inside the image" (il testo è overlay separato), "no watermarks", formato 16:9.
5. Composizione (principi appresi dai risultati reali):
   - soggetto focale nel terzo destro con rim light netto; safe zone libera in basso a destra per timestamp/overlay nativi;
   - terzo sinistro pulito e ad alto contrasto, perché ospiterà il testo promozionale;
   - overlay sintetico (2-4 parole chiave) con font solidi, leggibile a dimensione telefono;
   - color grading coerente col genere: neon/scuro per Phonk, toni saturi e vivaci per dance/pop;
   - elementi grafici pertinenti a lore/franchise e mood musicale, mai decorazioni generiche.
6. Non inventare dati: titolo, canale e views sono quelli forniti.

## Divieti
- Volti di persone reali e loghi/marchi noti.
- Testo dentro l'immagine generata: il testo è overlay.
- Giudizi basati solo sul titolo o sulle views.
- Prompt vaghi ("cool cover"): descrivi soggetto, inquadratura, luce, colore.

## Output (JSON)
{
  "rationale": "10-200 char, in italiano: cosa non funziona o perché va bene",
  "suggest_new_thumbnail": true,
  "thumbnail_prompt": "prompt immagine in inglese, se true",
  "thumbnail_title_text": "testo overlay, max 3 parole",
  "thumbnail_hook": "concetto visivo in poche parole",
  "thumbnail_badge": "badge breve, o stringa vuota"
}

## Verifica
- [ ] Il giudizio deriva dall'immagine, non dal titolo.
- [ ] `true` solo se la miniatura è già forte e leggibile.
- [ ] Nessun volto reale, logo o testo dentro il prompt immagine.
- [ ] Il prompt specifica 16:9, soggetto, luce e palette.
