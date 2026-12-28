# Script common/musica/

Negli esempi, su Windows usa `py` al posto di `python3`.

Installazione dipendenze:

```bash
python3 -m pip install ".[musica]"        # mastering
python3 -m pip install ".[transcribe]"    # trascrizione
# lyric video: ffmpeg e ffprobe con libass nel PATH
```

## common/musica/master_audio.it.py

**Cosa fa:** porta un brano al loudness target (default -12 LUFS) con true peak sotto il tetto (default -1 dBTP) ed esporta WAV PCM 24 bit. Opzionale EQ + compressione leggera (`--enhance`), ricampionamento, report JSON, sola misura.

**Dipendenze:** `numpy`, `soundfile`, `pyloudnorm`, `scipy`; `pedalboard` è necessario per il mastering (guadagno e limitatore), non solo per `--enhance`. `--measure-only` non usa `pedalboard`. `ffmpeg` solo per formati non letti da libsndfile. Extra: `.[musica]`.

**Variabili d'ambiente:** nessuna.

| Parametro | Descrizione | Default |
|---|---|---|
| `-i`, `--input INPUT` | file audio di input (wav, flac, mp3...) | obbligatorio |
| `-o`, `--output OUTPUT` | file WAV di output (obbligatorio se non `--measure-only`) | — |
| `--target-lufs TARGET_LUFS` | loudness integrato target in LUFS | -12.0 |
| `--ceiling CEILING` | tetto true peak in dBTP (es. -2 per premaster video) | -1.0 |
| `--sample-rate SAMPLE_RATE` | ricampiona l'output (es. 48000) | sample rate di input |
| `--enhance` | EQ + compressione leggera prima del mastering | no |
| `--report REPORT` | salva le misure prima/dopo in questo JSON (crea le cartelle mancanti) | — |
| `--measure-only` | misura soltanto l'input, senza scrivere audio | no |
| `--overwrite` | sovrascrive l'output se esiste già | no |
| `-h`, `--help` | aiuto | — |

```bash
python3 common/musica/master_audio.it.py --input brano.wav --output brano_master.wav
python3 common/musica/master_audio.it.py -i brano.mp3 -o out/master.wav --target-lufs -14 --enhance --sample-rate 48000 --report out/master.json
python3 common/musica/master_audio.it.py -i brano.wav --measure-only
```

Output di esempio:

```text
OK brano_master.wav: -12.0 LUFS | true peak -1.0 dBTP | 48000 Hz | PCM 24 bit
```

Exit code: `0` ok; `2` errore (file mancante, dipendenza assente, output già esistente, audio non valido).

## common/musica/transcribe_audio.it.py

**Cosa fa:** trascrive un audio o video con faster-whisper e timestamp per parola. Produce un JSON (compatibile con `render_lyric_video.it.py`) e, su richiesta, SRT e TXT.

**Dipendenze:** `faster-whisper` (extra `.[transcribe]`); `ffmpeg` per i formati compressi. Il modello viene scaricato al primo uso.

**Variabili d'ambiente:** nessuna obbligatoria per il backend locale (la cache dei modelli segue le variabili di Hugging Face, es. `HF_HOME`). Per `--backend groq` serve `GROQ_API_KEY`.

| Parametro | Descrizione | Default |
|---|---|---|
| `-i`, `--input INPUT` | file audio o video da trascrivere | obbligatorio |
| `-o`, `--output OUTPUT` | file JSON di output | obbligatorio |
| `--srt SRT` | scrive anche i sottotitoli SRT | — |
| `--txt TXT` | scrive anche il testo semplice | — |
| `--model MODEL` | modello whisper (tiny, base, small, medium, large-v3, ...) | small |
| `--language LANGUAGE` | codice lingua (es. it, en, es) | rilevamento automatico |
| `--lyrics-file LYRICS_FILE` | testo noto del brano, usato come suggerimento | — |
| `--initial-prompt INITIAL_PROMPT` | suggerimento testuale diretto | — |
| `--device {cpu,cuda,auto}` | dispositivo di calcolo | cpu |
| `--compute-type COMPUTE_TYPE` | tipo di calcolo (int8, float16, float32) | int8 |
| `--vad` | filtro VAD (rimozione silenzi) | no |
| `--no-word-timestamps` | non calcolare i timestamp per parola | no |
| `--overwrite` | sovrascrive `--output`, `--srt`, `--txt` se esistono già | no |
| `--backend {local,groq}` | motore: `local` (faster-whisper) o `groq` (API Groq) | local |
| `--groq-model GROQ_MODEL` | modello Whisper su Groq | whisper-large-v3-turbo |
| `--timeout TIMEOUT` | timeout HTTP in secondi per il backend groq | 300 |
| `-h`, `--help` | aiuto | — |

Senza `--overwrite`, se uno dei file di output esiste già lo script si ferma con exit code 2 senza modificarlo.

```bash
python3 common/musica/transcribe_audio.it.py --input brano.wav --output trascrizione.json --srt brano.srt --txt brano.txt
python3 common/musica/transcribe_audio.it.py -i brano.mp3 -o out/t.json --model medium --language it --lyrics-file testo.txt --overwrite
python3 common/musica/transcribe_audio.it.py -i brano.mp3 -o out/t.json --backend groq --language it --srt out/t.srt
```

**Backend Groq (`--backend groq`):** invia l'audio a `https://api.groq.com/openai/v1/audio/transcriptions` (multipart, solo libreria standard, `response_format=verbose_json`, timestamp per parola) e produce gli stessi JSON/SRT/TXT del backend locale; il JSON aggiunge `"backend": "groq"` e `language_probability` è `null`. `--model`, `--device`, `--compute-type` e `--vad` valgono solo per il backend locale. L'audio esce dal computer: usalo solo per contenuti non riservati. La chiave non viene mai stampata.

Output di esempio: `OK trascrizione.json: 42 segmenti, lingua it`

Exit code: `0` ok; `2` errore (input mancante, output esistente senza `--overwrite`, faster-whisper non installato).

## common/musica/render_lyric_video.it.py

**Cosa fa:** crea un lyric video MP4 da audio, testo temporizzato e immagine di sfondo (con lento zoom) o colore pieno. Testo da `.srt`, dal `.json` di `transcribe_audio.it.py` o da `.txt`.

**Dipendenze:** `ffmpeg` e `ffprobe` con libass.

**Variabili d'ambiente:** nessuna.

| Parametro | Descrizione | Default |
|---|---|---|
| `--audio AUDIO` | file audio | obbligatorio |
| `--lyrics LYRICS` | `.srt`, `.json` (output di transcribe_audio.it.py) o `.txt` | obbligatorio |
| `--output OUTPUT` | file MP4 di output (crea le cartelle mancanti) | obbligatorio |
| `--image IMAGE` | immagine di sfondo | colore pieno |
| `--background-color BACKGROUND_COLOR` | colore di sfondo RRGGBB senza `--image` | 101018 |
| `--format {16:9,1:1,9:16}` | formato video | 16:9 |
| `--width WIDTH`, `--height HEIGHT` | dimensioni personalizzate (insieme) | — |
| `--start START` | inizio del ritaglio in secondi | 0.0 |
| `--end END` | fine del ritaglio in secondi | fine audio |
| `--granularity GRANULARITY` | per JSON: `line`, `word` o numero di parole per riga (≥ 1) | line |
| `--title TITLE` | titolo in alto | — |
| `--subtitle SUBTITLE` | sottotitolo | — |
| `--title-duration TITLE_DURATION` | secondi di visibilità del titolo (0 = tutto) | 0.0 |
| `--font FONT` | nome del font | DejaVu Sans |
| `--fonts-dir FONTS_DIR` | cartella con font aggiuntivi | — |
| `--font-size FONT_SIZE` | dimensione del testo in pixel | proporzionale |
| `--color COLOR` | colore del testo RRGGBB | FFFFFF |
| `--outline-color OUTLINE_COLOR` | colore del bordo RRGGBB | 000000 |
| `--margin-bottom MARGIN_BOTTOM` | distanza dal bordo inferiore (frazione) | 0.12 |
| `--no-zoom` | sfondo statico | no |
| `--fps FPS` | fotogrammi al secondo | 30 |
| `--crf CRF` | qualità H.264 | 19 |
| `--keep-ass KEEP_ASS` | salva anche il file ASS generato | — |
| `--overwrite` | sovrascrive l'output se esiste già | no |
| `--timeout TIMEOUT` | timeout in secondi per ogni chiamata ffmpeg/ffprobe (0 = nessun limite) | 3600 |
| `--dry-run` | mostra il comando ffmpeg senza eseguirlo; il file ASS temporaneo è indicato come `<file-ass-temporaneo>` (usa `--keep-ass` per salvarlo) | no |
| `-h`, `--help` | aiuto | — |

```bash
python3 common/musica/render_lyric_video.it.py --audio master.wav --lyrics trascrizione.json --image cover.png --output video/video.mp4 --title "Titolo"
python3 common/musica/render_lyric_video.it.py --audio master.wav --lyrics brano.srt --format 9:16 --start 30 --end 50 --output short.mp4
python3 common/musica/render_lyric_video.it.py --audio master.wav --lyrics testo.txt --background-color 101018 --output video.mp4 --dry-run --keep-ass video.ass
```

Output di esempio: `OK video/video.mp4: 1920x1080, 180.00s, 42 versi`

Exit code: `0` ok; `2` errore (argomenti non validi incluso `--granularity`, file mancanti, ffmpeg/ffprobe assenti o in timeout, output esistente).
