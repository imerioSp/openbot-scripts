---
name: pacchetto-songwriting
description: Definisce il pacchetto di output di un brano (metadati, testi, SEO social, cover art) e le linee guida per canale ItPhonk, spim ai project e traduzioni. Usala quando prepari o revisioni un brano prima della produzione.
---

# Pacchetto songwriting

## Quando usarla
Prima di generare o revisionare un brano: fissa i campi di output, la linea guida del canale e il prompt della cover art. Non sostituisce la produzione (Suno/Gemini), la completa.

## Regola di lingua
- Note di produzione, arrangiamento e prompt cover art: in inglese.
- Testo e caption: nella lingua del mercato target.
- Se il mercato non è dichiarato, chiedilo in una sola scheda prima di scrivere.

## Campi di output (tutti obbligatori)
- `title`: titolo breve e virale.
- `bpm`: intero coerente col genere.
- `key`: tonalità (es. "F Minor").
- `mood`: descrizione breve.
- `music_specifications`: dettagli per la generazione audio (tempo, strumenti, batteria, basso, synth, voce, progressione, produzione).
- `lyrics_and_arrangement`: struttura completa con tag `[Intro] [Chorus] [Verse 1] [Pre-Chorus] [Verse 2] [Bridge] [Outro]`, cue di produzione in inglese e testo nella lingua del mercato.
- `youtube_titles`: esattamente 3 titoli ad alto CTR, 45-65 caratteri, meme/keyword esatta nei primi 35, niente clickbait fuorviante.
- `best_youtube_title_index` (0-2) e `youtube_title_rationale`.
- `hook_variants`: 3 varianti di gancio, max 3 parole ciascuna.
- `youtube_description`: SEO, gancio nelle prime 2 righe, 3-5 hashtag mirati in fondo.
- `tiktok_caption`: query cercabile (titolo + meme/genere + use-case) nei primi 100 caratteri, CTA breve, 3-5 hashtag di nicchia (niente #fyp/#foryou/#viral).
- `instagram_caption`: prima riga sotto 90 caratteri, 2-3 righe keyword-rich, CTA DM-condivisione, 3-5 hashtag mirati.
- `threads_post`: conversazionale, max 320 caratteri, domanda diretta, max 1 hashtag.
- `hashtags`: 10 hashtag mirati, senza `#`.
- `thumbnail_hook`: 2-3 parole MAIUSCOLE ad alto CTR.
- `cover_art_prompt`: prompt immagine inglese, dettagliato (vedi sotto).

## Hook e viralità
- Hook rapido entro 3-5 secondi: elemento audio insolito, gancio verbale o drop bizzarro.
- Contrasto estetico/semantico: testo ironico su produzione epica.
- Sezioni memeable con Break + Drop per l'UGC.
- POV in prima persona, micro-esperienze riconoscibili con twist umoristico.

## Linee guida per canale
### ItPhonk
- Hook citazione cult italiana entro i primi 3 secondi; drop 132-145 BPM con 808 distorti e voce iper-energica.
- Titolo SEO solo italiano: "Citazione Cult" + "Funk"; niente titoli bilingui.
- Replica i format top; evita i nomi già bocciati (esempio: Enrico Papi).
- Se la retention 0-3s è debole, anticipa il drop e alza l'energia vocale.

### spim ai project
- Snack/food trend globali exact-name, 128-150 BPM Eurodance; titolo 100% nome prodotto virale.
- Hook e drop entro 0-3 secondi: vocal hype o crunch.
- Evita cibi generici o ambigui senza hook.

### Traduzioni
- Release monolingua: un solo target (IT, CS, ES, EN, DE, FR); vietati titoli bilingui o versioni multiple nello stesso release.
- Localizza testo e fonetica, non BPM o formula dance; mantieni il gancio originale.
- Mantieni ritornelli virali e metrica nella lingua d'arrivo.

## Cover art
Il `cover_art_prompt` deve descrivere:
- soggetto centrale iconico e iper-riconoscibile, leggibile anche a 64x64 px;
- camera 1:1 editoriale, profondità di campo ridotta, sfondo pulito;
- rim lighting drammatico e separazione netta luci/ombre;
- palette dual-tone satura con un solo accento dominante;
- vincoli tecnici espliciti: "no text inside the image", "no watermarks", "3000x3000px resolution".

Divieto assoluto di testo, lettere, numeri, loghi o badge nell'immagine.

## Esempi
Usa pochi esempi reali: 2 brani vincenti del catalogo (replica energia, chiarezza e formato) e 1 anti-esempio (evita difetti e stile scartato). Niente liste lunghe.

## Verifica
- Tutti i campi sono presenti e non vuoti.
- 3 titoli YouTube, 3 hook, 10 hashtag; lunghezze rispettate.
- Cover prompt senza testo e con 3000x3000px.
- Testo nella lingua del mercato, note di produzione in inglese.
