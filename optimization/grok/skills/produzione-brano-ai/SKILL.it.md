---
name: "Produzione brano AI"
description: "Usala per ogni nuova canzone AI da produrre: traduzione di un brano con uno strumento di cover, oppure brano strumentale generato, usando gli script condivisi (incluso transcribe_audio.it.py) fino a master, video lungo, Short, pacchetto SEO e consegna su un archivio cloud. Non pubblica mai nulla."
---
# Produzione brano AI (dalla richiesta alla consegna)

## Regole fisse
- Non pubblicare mai nulla, su nessuna piattaforma. La pubblicazione la gestisce l'agente dei social, che chiede sempre l'ok all'utente.
- Traduzioni di brani altrui: niente Content ID e niente distributore digitale senza il permesso dell'editore. Pubblicazione solo dove consentito, con i credits completi dell'originale e la nota "adattamento non ufficiale generato con AI".
- Brani ispirati a giochi, film o marchi: nessun audio o campione originale, nessun logo o marchio nella grafica, titolo originale. Il nome del marchio va solo nei tag e nella descrizione, con la nota "fan-made tribute, not affiliated".
- Non stampare mai le chiavi API.
- Scegli il motore con le impostazioni predefinite del progetto. Chiedi all'utente solo se la richiesta non dice quale usare e non è chiaro dai default.
- Se l'idea arriva già decisa (lingua, motore, voce o strumentale), non rifare le domande.
- Per attività ripetitive (mastering, trascrizione, lyric video, misure audio) usa prima gli script condivisi e segui la skill degli script Python condivisi invece di riscrivere script da zero per ogni brano.

## 1. Testo e stile
- Traduzione: cerca struttura, BPM, tonalità, autori, editori e link ufficiale dell'originale. Scrivi un testo cantabile che rispetti sillabe e struttura, con i tag di sezione e le parole chiave del gancio lasciate in lingua originale se suonano meglio. Non copiare il testo originale completo.
- Scrivi un prompt di stile breve, più una riga di elementi da escludere.
- Salva il testo in UTF-8 sia come .txt sia come pagina .html con meta charset utf-8 e una textarea, da cui il browser copia il testo senza rovinare gli accenti. Non usare un server locale che non dichiara UTF-8.
- Strumentale: basta il prompt di stile (BPM, strumenti, mood), senza testo.

## 2. Generazione
- Cover: se serve l'originale, l'utente lo carica prima sul proprio account dello strumento di generazione. Incolla testo, stile, esclusioni e titolo. Prima di generare verifica che gli accenti siano corretti. Crea una sola volta, non scaricare nulla e riporta i link e le durate delle varianti.
- Fai scegliere la variante all'utente. Poi scarica solo quella, in WAV e non in MP3, se i download del piano sono limitati: controlla quanti ne restano.
- Generazione strumentale via API: usa la pipeline configurata dall'utente. Verifica lo strumentale con `musica/transcribe_audio.it.py` per escludere voci.
- Chiudi eventuali server locali avviati per il browser.

## 3. Mastering, video, SEO e consegna
- Mastering: usa `musica/master_audio.it.py` per portare l'audio a -12 LUFS con limitatore brickwall, true peak a -1 dBTP e WAV PCM 24 bit (`--input`, `--output`, `--target-lufs`, `--ceiling`, `--report`, `--measure-only`). Prima di passare l'audio in AAC 320k abbassa il ceiling del limitatore a circa -2 dBTP, così l'MP4 finale resta sotto -1 dBTP.
- Trascrizione: usa `musica/transcribe_audio.it.py` (`--input`, `--output`, `--srt`, `--txt`, `--language`, `--lyrics-file`) per ottenere i timestamp per parola, il file SRT e il testo sincronizzato su ciò che viene davvero cantato. Quando `GROQ_API_KEY` è configurata, preferisci `--backend groq`, tenendo il backend locale come fallback.
- Video 1920x1080 e Short 9:16: usa `musica/render_lyric_video.it.py` (`--audio`, `--lyrics`, `--image`, `--output`, `--format 16:9` per il video lungo e `--format 9:16 --start ... --end ...` per lo Short di 15-25 secondi sul gancio, più `--title`). Per lo strumentale, cover animata. Niente volti di persone reali né loghi. Prepara anche la miniatura.
- Pacchetto SEO nella lingua del video: 3 titoli, descrizione con credits e nota sui diritti, circa 15 tag, hashtag, titolo dello Short e playlist.
- Misura gli MP4 finali (LUFS, true peak, durata e risoluzione).
- Carica tutto in una sottocartella dedicata al brano nell'archivio cloud del progetto.
- Riporta i link, le misure, il titolo proposto e i versi incerti.

## 4. Consegna
- Un solo messaggio finale all'utente con i link, le misure e i versi da riascoltare.
- Passa i percorsi locali e i link all'agente dei social per l'anteprima, ricordandogli che serve l'ok esplicito dell'utente prima di pubblicare.

## Risparmio
- Non ripianificare: segui questi passaggi.
- Riusa gli script condivisi; se devi aggiungere un'opzione o un nuovo script riutilizzabile, versionalo lì seguendo la skill degli script Python condivisi.
- Delega solo i passaggi lunghi (testo, generazione, video) e accorpa il lavoro in pochi agenti.
- Non scaricare file solo per confrontarli in chat: manda i link.
