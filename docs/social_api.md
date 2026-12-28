# common/social_api.it.py

**Scopo:** consultare e gestire post e video su **YouTube**, **Instagram** e **TikTok** da riga di comando, usando solo le API ufficiali (niente scraping).

CLI per YouTube Data API v3, Instagram Graph API e TikTok Display/Content Posting API.

## Dipendenze

- Python 3.10+
- `requests` (installato con il pacchetto)
- YouTube con OAuth: `google-api-python-client`, `google-auth-oauthlib` → `pip install ".[google]"`

## Variabili d'ambiente

I valori vanno nell'ambiente o in un file locale passato con `--env-file` (mai nel repo). Un file `--env-file` non sovrascrive variabili già impostate.

| Variabile | Obbligatoria | Uso |
|---|---|---|
| `YT_CLIENT_SECRETS_FILE` | per OAuth YouTube (primo consenso) | percorso del JSON del client OAuth |
| `YT_TOKEN_FILE` | per OAuth YouTube | percorso del token salvato (creato al primo consenso) |
| `YT_API_KEY` | no | letture pubbliche YouTube senza OAuth |
| `IG_ACCESS_TOKEN` | per Instagram | token di accesso Meta |
| `IG_BUSINESS_ACCOUNT_ID` | per Instagram | ID dell'account IG Business/Creator |
| `IG_GRAPH_VERSION` | no | versione Graph API (default `v23.0`) |
| `IG_GRAPH_BASE` | no | default `https://graph.facebook.com` |
| `TIKTOK_ACCESS_TOKEN` | per TikTok | token di accesso TikTok |
| `TIKTOK_API_BASE` | no | default `https://open.tiktokapis.com` |
| `TIKTOK_PRIVACY_LEVEL` | no | privacy TikTok di default (default `SELF_ONLY`) |
| `SOCIAL_QUEUE_FILE` | no | percorso della coda locale |

Come ottenere le credenziali: [credenziali.md](credenziali.md).

## Uso

```bash
python3 common/social_api.it.py [--format json|table] [--notion] [--env-file .env] [--queue-file coda.json] <piattaforma> <comando> ...
```

Su Windows sostituisci `python3` con `py`.

### Opzioni globali

| Opzione | Descrizione |
|---|---|
| `-h`, `--help` | mostra l'aiuto |
| `--format {json,table}` | formato di output (default `json`) |
| `--notion` | aggiunge a ogni riga l'oggetto `notion` con i campi mappati (lo script non scrive su Notion) |
| `--env-file ENV_FILE` | file locale `KEY=VALUE` con le credenziali |
| `--queue-file QUEUE_FILE` | percorso della coda locale (default: `social_queue.json` nella **cartella corrente**, oppure `SOCIAL_QUEUE_FILE`) |

### YouTube

| Comando | Parametri |
|---|---|
| `youtube list` | `--mine` (solo video del canale autenticato), `--query`, `--channel-id`, `--limit` (default 25) |
| `youtube status VIDEO_ID` | — |
| `youtube schedule VIDEO_ID` | `--at` (obbligatorio, ISO 8601), `--dry-run` |
| `youtube metadata VIDEO_ID` | `--title`, `--description`, `--description-file`, `--tags` (separati da virgola), `--category-id`, `--language`, `--dry-run` |
| `youtube upload FILE` | `--title` (obbligatorio), `--description`, `--description-file`, `--tags`, `--category-id` (default 10), `--language`, `--privacy {private,unlisted,public}` (default private), `--publish-at`, `--thumbnail`, `--mime-type`, `--no-notify`, `--dry-run` |

`youtube schedule` legge prima lo `status` attuale del video e aggiorna solo `privacyStatus` e `publishAt`, conservando gli altri campi scrivibili (`license`, `embeddable`, `publicStatsViewable`, `selfDeclaredMadeForKids`, ...). Il video deve essere privato e la data futura. Con `--dry-run` e senza `YT_TOKEN_FILE` non viene fatta nessuna chiamata.

### Instagram

| Comando | Parametri |
|---|---|
| `instagram list` | `--limit` (default 20) |
| `instagram status CONTAINER_ID` | — |
| `instagram publish` | `--caption`, `--caption-file`, `--image-url` **oppure** `--video-url` (obbligatorio uno dei due), `--media-type {IMAGE,REELS,STORIES}`, `--wait-timeout` (default 600 s), `--dry-run` |
| `instagram schedule` | come `publish`, più `--at` (obbligatorio, ISO 8601); con `--dry-run` mostra l'anteprima e **non** scrive la coda |

### TikTok

| Comando | Parametri |
|---|---|
| `tiktok list` | `--limit` (default 10), `--cursor` |
| `tiktok info` | — |
| `tiktok creator-info` | — |
| `tiktok status PUBLISH_ID` | — |
| `tiktok publish` | `--video-url`, `--file`, `--title`, `--privacy {PUBLIC_TO_EVERYONE,MUTUAL_FOLLOW_FRIENDS,FOLLOWER_OF_CREATOR,SELF_ONLY}`, `--disable-comment`, `--disable-duet`, `--disable-stitch`, `--video-cover-timestamp-ms`, `--dry-run` |
| `tiktok schedule` | come `publish`, più `--at` (obbligatorio, ISO 8601); con `--dry-run` mostra l'anteprima e **non** scrive la coda |

### Coda locale

| Comando | Parametri |
|---|---|
| `queue list` | — |
| `queue cancel QUEUE_ID` | — |
| `queue run` | `--dry-run` (simula senza pubblicare e senza cambiare lo stato) |

La coda viene scritta in modo **atomico** (file temporaneo + `os.replace`) e protetta da un **lock** (`<coda>.lock`, `fcntl` su Unix/macOS, `msvcrt` su Windows): due `queue run` in parallelo non pubblicano due volte lo stesso elemento. La coda non contiene segreti. Prima di pubblicare, `queue run` marca l'elemento `in_progress` e salva la coda, cosi' un'interruzione non causa una doppia pubblicazione; se un elemento fallisce, nella coda viene salvato il messaggio d'errore reale (con i segreti mascherati). Un file di coda in cui un elemento non e' un oggetto JSON viene rifiutato con exit `2` e un messaggio chiaro.

## Esempi

```bash
# Linux/macOS
python3 common/social_api.it.py youtube list --mine --limit 10
python3 common/social_api.it.py youtube schedule VIDEO_ID --at 2030-01-31T18:00:00+01:00 --dry-run
python3 common/social_api.it.py youtube upload video.mp4 --title "Titolo" --publish-at 2030-01-31T18:00:00+01:00 --dry-run
python3 common/social_api.it.py instagram schedule --image-url https://example.com/cover.jpg --caption "Testo" --at 2030-01-31T18:00:00+01:00 --dry-run
python3 common/social_api.it.py tiktok schedule --file video.mp4 --title "Titolo" --at 2030-01-31T18:00:00+01:00 --dry-run
python3 common/social_api.it.py queue list
python3 common/social_api.it.py queue run --dry-run
```

```powershell
# Windows
py common/social_api.it.py youtube status VIDEO_ID
py common/social_api.it.py instagram publish --video-url https://example.com/reel.mp4 --caption "Testo" --dry-run
```

## Esempio di output

```json
[
  {
    "platform": "instagram",
    "title": "Testo",
    "status": "dry-run",
    "scheduled_at": "2030-01-31T17:00:00Z",
    "note": "{\"anteprima\": \"la coda NON viene scritta\", ...}"
  }
]
```

Gli errori sono JSON su stderr, ad esempio `{"error": "variabile d'ambiente mancante: IG_ACCESS_TOKEN (vedi README.md)"}`.

## Exit code

| Codice | Significato |
|---|---|
| 0 | comando eseguito |
| 2 | errore: argomenti non validi, credenziali mancanti, errore API o di rete, coda non leggibile |
| 130 | interrotto con Ctrl+C |

## Comportamento di rete

Le risposte 429 vengono ritentate per tutti i metodi (fino a 2 volte, rispettando `Retry-After`): la richiesta e' stata rifiutata e non eseguita. Le risposte 5xx e gli errori di rete transitori vengono ritentati solo per le richieste `GET`/`HEAD`, mai per `POST`/`PUT`, per non rischiare doppie pubblicazioni (es. `media_publish`).
