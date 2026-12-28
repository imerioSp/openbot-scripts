# openbot-scripts

Raccolta di script CLI riutilizzabili da chiunque. Ogni script è autonomo, si lancia da riga di comando da qualsiasi cartella, non contiene percorsi fissi, dati personali o segreti e usa solo API ufficiali quando esistono (niente scraping).

| Script | Cosa fa | Guida dettagliata |
|---|---|---|
| `common/social_api.py` | consulta/gestisce post e video su YouTube, Instagram e TikTok | [docs/social_api.md](docs/social_api.md) |
| `common/musica/master_audio.py` | masterizza un brano a -12 LUFS / -1 dBTP in WAV PCM 24 bit | [docs/musica.md](docs/musica.md#commonmusicamaster_audiopy) |
| `common/musica/transcribe_audio.py` | trascrive un brano con timestamp per parola (JSON, SRT, TXT); backend locale faster-whisper (default) o Groq (`--backend groq`) | [docs/musica.md](docs/musica.md#commonmusicatranscribe_audiopy) |
| `common/musica/render_lyric_video.py` | crea un lyric video 16:9, 9:16 o 1:1 da audio, testo e immagine | [docs/musica.md](docs/musica.md#commonmusicarender_lyric_videopy) |
| `common/trend/youtube_trends.py` | cerca video e suggerimenti di ricerca YouTube | [docs/trend.md](docs/trend.md#commontrendyoutube_trendspy) |
| `common/trend/google_trends.py` | confronta l'interesse di ricerca di più keyword | [docs/trend.md](docs/trend.md#commontrendgoogle_trendspy) |
| `common/trend/collect_public_feeds.py` | raccoglie novità da Hacker News, GitHub, Reddit e feed RSS/Atom, con anti-duplicati | [docs/trend.md](docs/trend.md#commontrendcollect_public_feedspy) |
| `common/trend/tavily_search.py` | ricerca web (Tavily Search) ed estrazione di testo da URL (Tavily Extract) | [docs/trend.md](docs/trend.md#commontrendtavily_searchpy) |
| `common/fisco/simulazione_royalty_2026.py` | simula IRPEF e addizionali su redditi extra senza P.IVA | [docs/fisco.md](docs/fisco.md#commonfiscosimulazione_royalty_2026py) |
| `common/fisco/simulazione_piva_ordinaria_2026.py` | confronta il netto con e senza P.IVA ordinaria | [docs/fisco.md](docs/fisco.md#commonfiscosimulazione_piva_ordinaria_2026py) |
| `optimization/grok/config/audit_grokbot.py` | audit in sola lettura di bot, skill, ambiente e repository git | [docs/config.md](docs/config.md) |
| `common/llm/free_llm.py` | chiama un modello LLM gratuito da riga di comando (prompt da `--prompt`, file o stdin) | [docs/free_llm.md](docs/free_llm.md) (dettagli anche sotto in README) |
| `common/seo/seo_audit.py` | audit SEO tecnico + GEO di un sito con `seo-audit`, riepilogo compatto | [docs/seo_audit.md](docs/seo_audit.md) |
| `common/seo/siteone_crawler.py` | crawl e analisi di un sito con `siteone-crawler`, riepilogo compatto | [docs/siteone_crawler.md](docs/siteone_crawler.md) |
| `common/seo/lighthouse_audit.py` | audit Lighthouse di una pagina (punteggi, metriche, audit non superati) | [docs/lighthouse_audit.md](docs/lighthouse_audit.md) |
| `common/qa/axe_audit.py` | audit di accessibilita' WCAG con axe-core | [docs/axe_audit.md](docs/axe_audit.md) |
| `common/docs/trafilatura_extract.py` | estrae il testo principale di una pagina (URL, file HTML o stdin) | [docs/trafilatura_extract.md](docs/trafilatura_extract.md) |
| `common/docs/normattiva_md.py` | converte norme italiane (XML Akoma Ntoso o URL normattiva.it) in Markdown | [docs/normattiva_md.md](docs/normattiva_md.md) |
| `common/docs/markitdown_convert.py` | converte documenti (PDF, DOCX, XLSX, HTML, CSV, ...) in Markdown | [docs/markitdown_convert.md](docs/markitdown_convert.md) |
| `common/llm/headroom_compress.py` | comprime log, JSON o testo per ridurre i token | [docs/headroom_compress.md](docs/headroom_compress.md) (dettagli anche sotto) |
| `common/docs/docling_convert.py` | converte PDF con tabelle complesse (e altri documenti) in Markdown o JSON | [docs/docling_convert.md](docs/docling_convert.md) |
| `common/docs/context7_docs.py` | cerca una libreria pubblica su Context7 e ne scarica la documentazione aggiornata | [docs/context7_docs.md](docs/context7_docs.md) |
| `common/data/duckdb_query.py` | esegue query SQL DuckDB su file CSV, JSON/NDJSON o Parquet | [docs/duckdb_query.md](docs/duckdb_query.md) (dettagli anche sotto) |
| `optimization/openbot/scripts/modal-embed-memories.py` | rigenera embedding delle memorie OpenBot e li salva in un sidecar JSON | [docs/modal-embed-memories.md](docs/modal-embed-memories.md) |
| `optimization/openbot/scripts/modal_embedding_integration.py` | modulo Python per salvare/cercare embedding memorie (Modal + similarità coseno) | [docs/modal_embedding_integration.md](docs/modal_embedding_integration.md) |
| `common/prompt_audit_periodic.py` | audit periodico dimensione prompt/AGENTS.md (caratteri, token stimati) | [docs/prompt_audit_periodic.md](docs/prompt_audit_periodic.md) |
| `common/windows/move-to-f.ps1` | sposta una cartella su `F:\UserData` e lascia una junction (Windows) | [docs/move-to-f.md](docs/move-to-f.md) |
| `common/windows/move-local-to-F.ps1` | sposta `C:\Users\ispag\.local` su `F:` con junction, via attività pianificata | [docs/move-local-to-F.md](docs/move-local-to-F.md) |
| `optimization/openbot/scripts/monitoraggio_token/monitoraggio_token.py` | monitoraggio giornaliero consumi token (routine OpenBot) | [docs/monitoraggio_token.md](docs/monitoraggio_token.md) |
| `optimization/openbot/scripts/activepieces/activepieces.py` | ottimizzazione flussi Activepieces / overlap automazioni (routine) | [docs/activepieces.md](docs/activepieces.md) |
| `optimization/openbot/scripts/agno/agno-memory.py` | integrazione memoria persistente Mem0 e schema prompt (routine) | [docs/agno.md](docs/agno.md) |
| `optimization/openbot/scripts/hermes/skills-patterns.py` | estrazione pattern ricorrenti da prompt/istruzioni (routine) | [docs/hermes.md](docs/hermes.md) |
| `optimization/openbot/scripts/langgraph/chain-redesign.py` | ridisegno catene agenti in grafo DAG con fallback (routine) | [docs/langgraph.md](docs/langgraph.md) |
| `optimization/openbot/scripts/n8n/` (workflow JSON) | ottimizzazione workflow n8n (nodi ridondanti/token) | [docs/n8n.md](docs/n8n.md) |
| `optimization/openbot/scripts/openclaw/openclaw.py` | routing intenti messaggi chat verso l'handler giusto (routine) | [docs/openclaw.md](docs/openclaw.md) |
| `optimization/openbot/scripts/pydantic-ai/schemas.py` | schemi typed per prompt/usage records (validazione) | [docs/pydantic-ai.md](docs/pydantic-ai.md) |
| `optimization/openbot/scripts/smolagents/smolagents.py` | ottimizzazione/compattazione prompt con toolset essenziale (routine) | [docs/smolagents.md](docs/smolagents.md) |
| `optimization/openbot/scripts/triage_jira/triage_jira.py` | triage rapido issue Jira MYP (routine) | [docs/triage_jira.md](docs/triage_jira.md) |
| `common/cli_wrap.py` | modulo interno condiviso dai wrapper CLI (risoluzione binari, exit code, timeout) | [docs/cli_wrap.md](docs/cli_wrap.md) (modulo interno) |
| `common/openbot_io.py` | modulo interno condiviso (CSV safe, scrittura atomica, output) | [docs/openbot_io.md](docs/openbot_io.md) (modulo interno) |

Le guide in `docs/` riportano per ogni script: scopo, dipendenze, variabili d'ambiente, **tutti i parametri CLI** (allineati a `--help`), esempi, output di esempio ed exit code. Credenziali YouTube, Instagram e TikTok: [docs/credenziali.md](docs/credenziali.md).

## Skill OpenBot

Le skill riutilizzabili degli agenti OpenBot, in versione generica (senza dati personali o segreti), sono in [`optimization/openbot/skill/`](optimization/openbot/skill/README.md) con la tabella completa. Ogni skill ha la sua guida in `docs/skill-<slug>.md` (scopo, quando usarla, esempio).

## Requisiti e installazione

- Python 3.10 o successivo.
- `ffmpeg`/`ffprobe` (con libass) per `common/musica/render_lyric_video.py` e per i formati audio compressi.

```bash
# Linux/macOS
git clone <url-del-repo> openbot-scripts
cd openbot-scripts
python3 -m venv .venv && source .venv/bin/activate
python3 -m pip install -e .            # base: requests
python3 -m pip install -e ".[google]"     # YouTube OAuth (common/social_api.py)
python3 -m pip install -e ".[musica]"     # numpy, soundfile, pyloudnorm, pedalboard, scipy, soxr
python3 -m pip install -e ".[transcribe]" # faster-whisper
python3 -m pip install -e ".[trends]"     # pytrends, pandas
python3 -m pip install -e ".[dev]"        # pytest, ruff, mypy
python3 -m pip install -e ".[all]"        # tutti gli extra
```

```powershell
# Windows
git clone <url-del-repo> openbot-scripts
cd openbot-scripts
py -m venv .venv; .venv\Scripts\Activate.ps1
py -m pip install -e ".[all]"
```

Si può anche usare il repo senza installarlo: `python3 common/social_api.py --help` (basta `pip install requests`). Gli script delle sottocartelle trovano i moduli condivisi `common/openbot_io.py` e `common/cli_wrap.py` nella cartella `common/`.

## Esempi rapidi

```bash
python3 common/social_api.py youtube status VIDEO_ID
python3 common/social_api.py instagram schedule --image-url https://example.com/c.jpg --at 2030-01-31T18:00:00+01:00 --dry-run
python3 common/musica/master_audio.py -i brano.wav -o master.wav
python3 common/musica/transcribe_audio.py -i brano.wav -o trascrizione.json --srt brano.srt
python3 common/musica/render_lyric_video.py --audio master.wav --lyrics brano.srt --output video.mp4 --dry-run
python3 common/trend/youtube_trends.py suggest "traduzione" --language it
python3 common/trend/collect_public_feeds.py --days 1 --query "MCP server" --format md
python3 common/trend/tavily_search.py --mode search --query "free tier LLM" --max-results 5
python3 common/llm/free_llm.py --provider openrouter --prompt "Rispondi solo OK" --json
python3 common/fisco/simulazione_royalty_2026.py --lordi 1000 3000 --aliquota-marginale 33
python3 common/fisco/simulazione_piva_ordinaria_2026.py --utili 3000 5000
python3 optimization/grok/config/audit_grokbot.py --json
```

Su Windows sostituisci `python3` con `py`.

## Variabili d'ambiente (riepilogo)

Solo nomi: i valori vanno nell'ambiente o in un `.env` locale, mai nel repo.

| Variabile | Script | Uso |
|---|---|---|
| `YT_CLIENT_SECRETS_FILE`, `YT_TOKEN_FILE` | `common/social_api.py` | OAuth YouTube |
| `YT_API_KEY` | `common/social_api.py` | letture pubbliche YouTube |
| `IG_ACCESS_TOKEN`, `IG_BUSINESS_ACCOUNT_ID`, `IG_GRAPH_VERSION`, `IG_GRAPH_BASE` | `common/social_api.py` | Instagram |
| `TIKTOK_ACCESS_TOKEN`, `TIKTOK_API_BASE`, `TIKTOK_PRIVACY_LEVEL` | `common/social_api.py` | TikTok |
| `SOCIAL_QUEUE_FILE` | `common/social_api.py` | percorso coda (default `social_queue.json` nella cartella corrente) |
| `YOUTUBE_API_KEY` (o `YT_API_KEY`) | `common/trend/youtube_trends.py` | chiave API per `search` |
| `GITHUB_TOKEN` / `GH_TOKEN`, `COLLECT_USER_AGENT` | `common/trend/collect_public_feeds.py` | facoltative |
| `AGENT_DATA_DIR`, `AUDIT_*` | `optimization/grok/config/audit_grokbot.py` | percorsi facoltativi |
| `OPENROUTER_API_KEY` | `common/llm/free_llm.py` | provider `openrouter` |
| `GEMINI_API_KEY` | `common/llm/free_llm.py` | provider `gemini` |
| `GROQ_API_KEY` | `common/llm/free_llm.py`, `common/musica/transcribe_audio.py` | provider `groq`; backend `--backend groq` |
| `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID` | `common/llm/free_llm.py` | provider `cloudflare` |
| `AI_GATEWAY_API_KEY` (o `VERCEL_OIDC_TOKEN`) | `common/llm/free_llm.py` | provider `vercel` |
| `OVH_AI_ENDPOINTS_ACCESS_TOKEN` | `common/llm/free_llm.py` | provider `ovh`, facoltativa (tier anonimo senza chiave) |
| `TAVILY_API_KEY` | `common/trend/tavily_search.py` | chiave API Tavily |
| `CONTEXT7_API_KEY` | `common/docs/context7_docs.py` | facoltativa (l'API pubblica funziona senza chiave) |
| `DOCLING_BIN` | `common/docs/docling_convert.py` | facoltativa, percorso dell'eseguibile `docling` |

## Note di comportamento

- `instagram schedule --dry-run` e `tiktok schedule --dry-run` mostrano l'anteprima senza scrivere la coda.
- La coda è scritta in modo atomico e con lock per evitare doppie pubblicazioni.
- `youtube schedule` conserva i campi `status` esistenti del video.
- I CSV esportati dagli script `common/trend/` neutralizzano le formule (`=`, `+`, `-`, `@`, tab, CR).
- Le cartelle di output mancanti vengono create automaticamente.

## Sicurezza

- Nessun token hardcoded: solo variabili d'ambiente o `--env-file`.
- Token e chiavi (`IG_ACCESS_TOKEN`, `TIKTOK_ACCESS_TOKEN`, `YT_API_KEY`, `YOUTUBE_API_KEY`, ...) vengono mascherati negli errori.
- `.env`, token, coda e file di lock sono esclusi da git.
- Le pubblicazioni sono reali: usa `--dry-run` per provare.

## Limiti delle API (indicativi)

- **YouTube Data API v3:** quota giornaliera 10.000 unità; `search.list` 100, `videos.insert` 1600, `videos.update` 50, `videos.list` 1.
- **Instagram Graph API:** solo account Business/Creator collegato a una Pagina Facebook; media raggiungibili via URL pubblico.
- **TikTok:** pubblicazione diretta solo con app approvata, altrimenti post `SELF_ONLY`.

## common/llm/

### common/llm/free_llm.py

CLI generica per delegare a un modello gratuito richieste di coding, calcoli o ricerca, cosi' da risparmiare crediti. Usa solo la libreria standard di Python. Le chiavi si leggono solo dalle variabili d'ambiente e non vengono mai stampate (anche gli errori HTTP sono ripuliti).

| Provider | Modello predefinito | Variabile d'ambiente | Endpoint |
|---|---|---|---|
| `openrouter` (default) | `prime-intellect/intellect-4:free` | `OPENROUTER_API_KEY` | `https://openrouter.ai/api/v1/chat/completions` |
| `gemini` | `gemini-helium` | `GEMINI_API_KEY` | `https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent` |
| `ovh` | `Olala-v1.0-mini-7A1B` (gratuito) | nessuna (tier anonimo UE, 2 richieste/min per IP e modello); facoltativa `OVH_AI_ENDPOINTS_ACCESS_TOKEN` | `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/chat/completions` |
| `groq` | `openai/gpt-oss-120b` (fallback `qwen/qwen3.8-27b`) | `GROQ_API_KEY` | `https://api.groq.com/openai/v1/chat/completions` |
| `cloudflare` | `@cf/meta/llama-3.3-70b-instruct-fp8-fast` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1/chat/completions` |
| `vercel` | `google/gemini-2.5-flash-lite` | `AI_GATEWAY_API_KEY` (oppure `VERCEL_OIDC_TOKEN`) | `https://ai-gateway.vercel.sh/v1/chat/completions` |

```powershell
# INTELLECT-4 su OpenRouter (coding, Python, task lunghi)
py common/llm/free_llm.py --provider openrouter --prompt "Scrivi una funzione Python che ..."

# Gemini Helium (solo dati non privati e non sensibili)
py common/llm/free_llm.py --provider gemini --prompt-file richiesta.txt --system "Rispondi in italiano"

# Prompt da stdin, risposta JSON grezza, salvataggio su file
Get-Content richiesta.txt | py common/llm/free_llm.py --provider openrouter --prompt - --json --output risposta.json

# Anteprima di endpoint e payload senza chiamare l'API e senza mostrare le chiavi
py common/llm/free_llm.py --provider gemini --prompt "test" --dry-run

# Modello alternativo
py common/llm/free_llm.py --provider openrouter --model altro/modello:free --prompt "..." --max-tokens 500 --temperature 0.2

# OVHcloud AI Endpoints (anonimo, UE, nessuna chiave)
py common/llm/free_llm.py --provider ovh --prompt "Riassumi questo testo pubblico ..."

# Groq (fallback automatico su qwen/qwen3.8-27b se 429/5xx)
py common/llm/free_llm.py --provider groq --prompt "..."

# Cloudflare Workers AI e Vercel AI Gateway
py common/llm/free_llm.py --provider cloudflare --prompt "..."
py common/llm/free_llm.py --provider vercel --prompt "..." --dry-run

# OpenRouter senza fallback, oppure con una catena personalizzata
py common/llm/free_llm.py --provider openrouter --prompt "..." --no-fallback
py common/llm/free_llm.py --provider openrouter --prompt "..." --fallback-models "z-ai/glm-5.3:free,openrouter/free"
```

Opzioni principali: `--provider`, `--model`, `--prompt` / `--prompt-file` / stdin (`-`), `--system`, `--temperature`, `--max-tokens`, `--timeout`, `--json` (JSON grezzo; di default stampa solo il testo), `--output`, `--no-fallback`, `--fallback-models`, `--dry-run`.

Fallback automatico: per `openrouter` (e `groq`), se un modello risponde HTTP 429 o 5xx (anche con errore 429/5xx nel corpo della risposta) **oppure restituisce un `content` nullo, vuoto o di soli spazi** (tipico di alcuni modelli reasoning free che consumano i token nel ragionamento) lo script prova il modello successivo. Catena OpenRouter predefinita: `prime-intellect/intellect-4:free` -> `nvidia/nemotron-3.5-super-vl:free` -> `particle-ai/particle-1:free` -> `z-ai/glm-5.3:free` -> `google/gemma-4-31b-it:free` -> `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` -> `recursive/flint-v1.1:free` -> `nvidia/nemotron-3.5-lightning:free` -> `openrouter/free`. I due modelli NVIDIA Nemotron 3.5 (`nvidia/nemotron-3.5-super-vl:free`, 1M di contesto e multimodale, primo fallback dopo INTELLECT-4, e `nvidia/nemotron-3.5-lightning:free`) sono gratuiti (`$0`) e si usano con la stessa `OPENROUTER_API_KEY`.

Modelli reasoning e `--max-tokens`: per i modelli reasoning (`nvidia/nemotron-3.5-super-vl:free`, `nvidia/nemotron-3.5-lightning:free`, `recursive/flint-v1.1:free`, `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` e in generale i modelli con `reasoning` o `thinking` nel nome) un `--max-tokens` esplicito inferiore a 256 viene alzato a 256, perche' con un budget basso consumano i token nel ragionamento e restituiscono un `content` vuoto. Valori da 256 in su restano invariati; se `--max-tokens` non viene indicato non viene inviato alcun limite. I modelli non reasoning non vengono modificati. Entrambi i Nemotron 3.5 usano token di ragionamento: con `max_tokens` 32 la risposta live ha `content` nullo (`finish_reason: length`), con 256 restituisce il testo. Il limite effettivo si vede anche con `--dry-run`.

Se tutti i modelli restituiscono una risposta vuota lo script esce con codice 1. Se scatta il fallback, il modello effettivamente usato viene scritto su stderr (`modello usato: ...`) e, con `--json`, nel campo `_free_llm` (`used_model`, `requested_model`, `attempts`). Senza fallback l'output `--json` resta la risposta grezza del provider. Gli errori non legati ai limiti (es. 401, 404) non attivano il fallback.

Limiti e privacy:

- **Privacy free tier (tutti i provider):** i modelli gratuiti e le quote gratuite, incluso `gemini-helium`, vanno usati solo su dati non privati e non sensibili, mai dati fiscali o personali (nel free tier il fornitore puo' usare i prompt per migliorare i propri prodotti). Per dati riservati usare script locali.
- **Limiti:** i modelli free hanno limiti giornalieri e di frequenza; in caso di HTTP 429 (rate limit) riprovare piu' tardi o usare un altro modello free. Un HTTP 402 su Gemini indica crediti/fatturazione del progetto Google esauriti.
- **OVHcloud:** il tier anonimo consente 2 richieste al minuto per IP e per modello. Nel catalogo risultano a prezzo zero i modelli OVHcloud `Olala-v1.0-*`; altri modelli (es. `DeepSeek-V4.1-Flash-1017`) hanno un prezzo e in anonimo possono rispondere 429: scegli il modello con `--model` dopo aver controllato il catalogo.
- **Cloudflare Workers AI** (quota gratuita giornaliera di Neurons) e **Vercel AI Gateway** (crediti del piano) sono riserve: controlla consumi e costi del tuo account.
- **Antigravity Remote Agents:** per lavori di coding lunghi eseguiti manualmente da Imerio (web, desktop, CLI o mobile) si possono usare gli Antigravity Remote Agents sul suo account Google, spostando il lavoro fuori dai bot; non e' uno script e non va automatizzato dai bot.

## common/trend/tavily_search.py

Wrapper CLI generico per Tavily Search API e Tavily Extract API, solo libreria standard. La chiave si legge solo da `TAVILY_API_KEY` e non viene mai stampata (anche gli errori HTTP sono ripuliti). Invia solo query e URL pubblici.

```bash
python3 common/trend/tavily_search.py --mode search --query "free tier LLM dicembre" --topic news --max-results 5
python3 common/trend/tavily_search.py --mode search --query "promo banche" --depth advanced --json --output risultati.json
python3 common/trend/tavily_search.py --mode extract --urls https://example.com/regolamento https://example.com/termini --depth advanced
python3 common/trend/tavily_search.py --query "test" --dry-run
```

Opzioni: `--mode search|extract` (default `search`), `--query`, `--urls` (uno o piu', anche separati da virgola, max 20), `--depth basic|advanced`, `--max-results` (0-20, default 5), `--topic general|news`, `--include-answer`, `--timeout`, `--json`, `--output`, `--dry-run`. Exit code: 0 ok; 1 errore (chiave mancante, parametri non validi, errore API). Dettagli in [docs/trend.md](docs/trend.md#commontrendtavily_searchpy).

## Wrapper dei tool esterni (common/seo/, common/qa/, common/docs/, common/llm/)

Questi script richiamano tool esterni gia' installati e ne restituiscono un output compatto, pensato per essere letto dai bot. Usano solo la libreria standard e il modulo condiviso `common/cli_wrap.py` nella cartella `common/`.

Convenzioni comuni:

- **Binario:** cercato nel `PATH` (`shutil.which`), poi in `~/.local/bin`; si puo' forzare con `--bin PERCORSO`. Se manca, exit 2 con un messaggio chiaro.
- **Opzioni comuni:** `--dry-run` (stampa il comando risolto senza eseguirlo), `--timeout` (secondi), `--output/-o` (file invece di stdout), `--format`.
- **Exit code:** 0 ok; 1 errore del tool o risultato non valido; 2 argomenti, input, URL o binario non validi; 124 timeout. Allo scadere del timeout vengono chiusi anche i processi figli (es. Chrome).
- I file temporanei sono sempre rimossi; nessun percorso fisso, nessun segreto.

```bash
# common/seo/seo_audit.py: punteggi SEO/GEO e findings P1/P2/P3 (--save-report conserva il JSON completo)
python3 common/seo/seo_audit.py https://example.com --max-pages 20
python3 common/seo/seo_audit.py https://example.com --format json --output audit.json

# common/seo/siteone_crawler.py: punteggi, statistiche, problemi CRITICAL/WARNING e 404 (max 100 URL di default)
python3 common/seo/siteone_crawler.py https://example.com --max-urls 50
python3 common/seo/siteone_crawler.py https://example.com --single-page --format json

# common/seo/lighthouse_audit.py: Chrome headless con --chrome-flags="--headless=new --no-sandbox" (sovrascrivibile)
python3 common/seo/lighthouse_audit.py https://example.com --categories seo,accessibility
python3 common/seo/lighthouse_audit.py https://example.com --preset desktop --chrome-flags="--headless=new"

# common/qa/axe_audit.py: violazioni WCAG per impatto (tag predefiniti wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa)
python3 common/qa/axe_audit.py https://example.com
python3 common/qa/axe_audit.py https://example.com --format json --fail-on-violations

# common/docs/trafilatura_extract.py: testo principale da URL, file HTML (--input) o stdin
cat pagina.html | python3 common/docs/trafilatura_extract.py
python3 common/docs/trafilatura_extract.py --url https://example.com/articolo --format markdown

# common/docs/normattiva_md.py: XML Akoma Ntoso locale o URL di normattiva.it; --art estrae un articolo
python3 common/docs/normattiva_md.py --input legge.xml --output legge.md
python3 common/docs/normattiva_md.py --input legge.xml --art 4

# common/docs/markitdown_convert.py: uno o piu' file, oppure stdin (-); conversione locale
python3 common/docs/markitdown_convert.py documento.pdf --output documento.md
cat pagina.html | python3 common/docs/markitdown_convert.py - --extension .html

# common/llm/headroom_compress.py: compressione log/JSON/testo; --format json aggiunge le statistiche sui token
python3 common/llm/headroom_compress.py esecuzione.log --stats
cat dati.json | python3 common/llm/headroom_compress.py --format json
```

Note sui tool:

- `seo-audit` di default esce con 1 se ci sono findings P1; il wrapper usa `--fail-on never` e riporta comunque i findings. Con `--strict` l'exit 1 del tool viene propagato.
- `siteone-crawler` scrive normalmente report e cache nella cartella corrente: il wrapper lo esegue in una cartella temporanea e disattiva i report HTML/TXT.
- `trafilatura` 2.x blocca il download da indirizzi non pubblici (protezione SSRF) e stampa un warning innocuo se manca PySocks: il wrapper lo filtra. Per pagine locali usa `--input` o stdin.
- `headroom` 0.46.0 non ha un sottocomando CLI per comprimere file: il wrapper ricava dallo shebang di `headroom` l'interprete Python del suo ambiente (oppure usa `--python`) e chiama `headroom.compress`. Di default usa una compressione deterministica senza modelli ML; `--lossless` usa la modalita' agente, che densifica senza rimuovere contenuto. Sui log la compressione predefinita e' **con perdita**: tiene errori, avvisi e righe finali e sostituisce il resto con un marcatore. Lo stato interno di Headroom finisce in una cartella temporanea, non in `~/.headroom`.
- `markitdown` viene cercato anche nella cartella dell'interprete Python corrente; le opzioni cloud (Document Intelligence, Content Understanding) non sono usate.
- Per convertire i **PDF** serve l'extra PDF di markitdown nell'interprete che esegue `markitdown` (vedi lo shebang di `which markitdown`): installa `markitdown[pdf]`. Senza, markitdown esce con `MissingDependencyException`.

## common/data/duckdb_query.py, common/docs/docling_convert.py, common/docs/context7_docs.py

### common/data/duckdb_query.py

Esegue una query SQL DuckDB su file CSV, JSON/NDJSON o Parquet usando un database in memoria (nessun file modificato). La query puo' leggere i file direttamente oppure usare le viste registrate con `--input`: `--input FILE` crea la vista `input` (ripetibile: `input1`, `input2`, ...), `--input NOME=FILE` crea la vista `NOME`. Richiede `duckdb` (installabile con pip).

```bash
python3 common/data/duckdb_query.py --input stats.csv --query "SELECT canale, sum(views) AS tot FROM input GROUP BY canale ORDER BY tot DESC"
python3 common/data/duckdb_query.py --input post=posts.csv --input stats=stats.parquet --query "SELECT p.id, s.views FROM post p JOIN stats s USING (id)" --format json
python3 common/data/duckdb_query.py --sql-file report.sql --format csv --output report.csv
python3 common/data/duckdb_query.py --input dati.csv --query "SELECT * FROM input" --dry-run
```

Parametri: `--query/-q` oppure `--sql-file` (`-` = stdin), `--input/-i` (ripetibile), `--format/-f table|json|csv` (default `table`), `--output/-o`, `--dry-run`. Exit code: 0 ok; 1 errore SQL/lettura; 2 argomenti non validi o `duckdb` mancante.

### common/docs/docling_convert.py

Converte documenti, soprattutto PDF con tabelle complesse, in Markdown o JSON con il tool esterno `docling` (conversione locale; al primo uso docling scarica i propri modelli). Piu' lento e pesante di `markitdown_convert.py`, ma ricostruisce meglio le tabelle: usalo quando le tabelle contano. Il binario viene cercato tra `--docling-bin`, `DOCLING_BIN`, `~/.local/share/docling-venv/bin/docling` (venv dedicato consigliato: `python3 -m venv ~/.local/share/docling-venv && ~/.local/share/docling-venv/bin/pip install docling`), poi `docling` nel PATH o in `~/.local/bin`.

```bash
python3 common/docs/docling_convert.py regolamento.pdf --output regolamento.md
python3 common/docs/docling_convert.py tabella.pdf --format json --output tabella.json
python3 common/docs/docling_convert.py scansione.pdf --no-ocr --timeout 600
python3 common/docs/docling_convert.py tabella.pdf --dry-run
```

Parametri: `input`, `--format/-f md|json` (default `md`), `--output/-o`, `--ocr/--no-ocr`, `--tables/--no-tables`, `--timeout` (default 900 s), `--docling-bin`, `--dry-run`. Exit code: 0 ok; 1 errore di conversione; 2 argomenti, input o binario non validi; 124 timeout.

### common/docs/context7_docs.py

Cerca una libreria pubblica su Context7 e ne scarica la documentazione aggiornata (utile per API di librerie pubbliche, es. Next.js, Zod, Pydantic). Solo libreria standard. Usa **solo per librerie e documentazione pubbliche**: nome e topic vengono inviati a Context7. Senza chiave usa l'API pubblica; `CONTEXT7_API_KEY` (facoltativa) viene inviata come Bearer e non viene mai stampata.

```bash
python3 common/docs/context7_docs.py --library zod --topic schema
python3 common/docs/context7_docs.py --library-id /vercel/next.js --topic generateMetadata --tokens 3000
python3 common/docs/context7_docs.py --library pydantic --search-only
python3 common/docs/context7_docs.py --library react --json --output react-docs.json
python3 common/docs/context7_docs.py --library react --dry-run
```

Parametri: `--library/-l` oppure `--library-id`, `--topic/-t`, `--tokens`, `--search-only`, `--json`, `--output/-o`, `--timeout` (default 30 s), `--dry-run`. Exit code: 0 ok; 1 errore di rete/API o libreria non trovata; 2 argomenti non validi.

## Sviluppo e test

```bash
python3 -m pip install -e ".[dev]"
python3 -m py_compile $(git ls-files '*.py')
ruff check .
ruff format --check .
mypy --ignore-missing-imports .
python3 -m pytest -v
```

La CI (`.github/workflows/tests.yml`) esegue gli stessi controlli.

Nota: i 13 file in `tests/*.py` sono test automatici per sviluppo/CI e non fanno parte della documentazione utente degli script.

## Convenzione documentazione

- Ogni script utente ha una riga nella tabella sopra e, quando utile, una guida dedicata in `docs/`.
- Gli script in `docs/*.py` che sono tool CLI seguono la stessa convenzione (riga in README + file `docs/<nome>.md`).
- `common/cli_wrap.py` e `common/openbot_io.py` sono moduli interni (non CLI): hanno una doc tecnica breve in `docs/` ma non richiedono esempi d'uso come comando.
