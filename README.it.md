# openbot-scripts

Script CLI riutilizzabili e skill OpenBot / Grok. Installabili per lingua — **default: inglese**.

## 1. Scarica il repo

```bash
git clone https://github.com/imerioSp/openbot-scripts.git
cd openbot-scripts
```

## 2. Installa

```bash
# Linux/macOS
python3 -m venv .venv && source .venv/bin/activate
python3 -m pip install -e .            # base: requests
python3 -m pip install -e ".[all]"     # tutti gli extra (opzionale)
```

```powershell
# Windows
py -m venv .venv; .venv\Scripts\Activate.ps1
py -m pip install -e ".[all]"
```

Richiede Python 3.10 o successivo. Si possono anche lanciare gli script senza installarli: `python3 <script> --help` (basta `pip install requests`).

## 3. Scegli una lingua (default: inglese)

I file sono pubblicati per lingua con un suffisso. Lingua di default = inglese (`en`).

| Cosa | Canonico / default | Altre lingue |
|---|---|---|
| Script Python | `nome.it.py` (italiano, canonico: coperto dai test) | `nome.en.py`, `nome.fr.py`, `nome.es.py`, `nome.de.py`, `nome.pt.py` |
| Skill | `SKILL.it.md` | `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md` |
| README / docs | `README.md` (default EN) | `README.en.md`, `README.it.md`, `README.fr.md`, `README.es.md`, `README.de.md`, `README.pt.md` |

Per usare una lingua, copia solo i file con quel suffisso (più i moduli condivisi `common/openbot_io.it.py` e `common/cli_wrap.it.py` se uno script li richiede):

```bash
# Esempio: usa i file skill in francese
cp optimization/openbot/skill/<slug>/SKILL.fr.md <destinazione>/
```

```bash
# Esempio: usa i file script in inglese
cp common/llm/free_llm.en.py <destinazione>/
```

Convenzione completa: `i18n/README.md`. Gli script mantengono comportamento e parametri CLI identici in ogni lingua; cambia solo il testo rivolto all'utente. Logica, chiavi JSON, nomi di variabili d'ambiente, nomi di tool/agenti/variabili e path non vengono mai tradotti.

## 4. Catalogo script — scarica, installa, usa

Ogni riga: script, cosa fa, comando di installazione/uso rapido. I dettagli completi (benefici, come usarlo, quando usarlo, codici di uscita) sono in `docs/<nome>.md`.

| Area | Script | Cosa fa | Uso rapido |
|---|---|---|---|
| LLM | `common/llm/free_llm.it.py` | Chiama un LLM gratuito (OpenRouter, Gemini, Groq, Cloudflare, Vercel, OVH) da CLI | `python3 common/llm/free_llm.it.py --provider openrouter --prompt "..."` |
| LLM | `common/llm/headroom_compress.it.py` | Comprime log / JSON / testo per ridurre i token | `python3 common/llm/headroom_compress.it.py file.log --stats` |
| Docs | `common/docs/trafilatura_extract.it.py` | Estrae il testo principale da URL / file HTML / stdin | `python3 common/docs/trafilatura_extract.it.py --url https://example.com` |
| Docs | `common/docs/normattiva_md.it.py` | Converte leggi italiane (XML Akoma Ntoso / normattiva.it) in Markdown | `python3 common/docs/normattiva_md.it.py --input legge.xml --output legge.md` |
| Docs | `common/docs/markitdown_convert.it.py` | Converte PDF / DOCX / XLSX / HTML / CSV in Markdown | `python3 common/docs/markitdown_convert.it.py doc.pdf --output doc.md` |
| Docs | `common/docs/docling_convert.it.py` | Converte PDF con tabelle complesse in Markdown o JSON | `python3 common/docs/docling_convert.it.py tabella.pdf --format json` |
| Docs | `common/docs/context7_docs.it.py` | Scarica doc aggiornate di una libreria pubblica da Context7 | `python3 common/docs/context7_docs.it.py --library zod --topic schema` |
| Dati | `common/data/duckdb_query.it.py` | Esegue query DuckDB SQL su CSV / JSON / Parquet | `python3 common/data/duckdb_query.it.py --input d.csv --query "SELECT * FROM input"` |
| SEO | `common/seo/seo_audit.it.py` | Audit tecnico SEO + GEO di un sito | `python3 common/seo/seo_audit.it.py https://example.com` |
| SEO | `common/seo/siteone_crawler.it.py` | Esegue crawl e analisi di un sito | `python3 common/seo/siteone_crawler.it.py https://example.com` |
| SEO | `common/seo/lighthouse_audit.it.py` | Audit Lighthouse di una pagina | `python3 common/seo/lighthouse_audit.it.py https://example.com` |
| QA | `common/qa/axe_audit.it.py` | Audit accessibilità WCAG con axe-core | `python3 common/qa/axe_audit.it.py https://example.com` |
| Social | `common/social_api.it.py` | Pubblica / gestisce YouTube, Instagram, TikTok | `python3 common/social_api.it.py youtube status VIDEO_ID` |
| Trend | `common/trend/youtube_trends.it.py` | Cerca video e suggerimenti YouTube | `python3 common/trend/youtube_trends.it.py suggest "query"` |
| Trend | `common/trend/google_trends.it.py` | Confronta l'interesse di ricerca tra keyword | `python3 common/trend/google_trends.it.py ...` |
| Trend | `common/trend/collect_public_feeds.it.py` | Raccoglie Hacker News / GitHub / Reddit / feed RSS | `python3 common/trend/collect_public_feeds.it.py --days 1` |
| Trend | `common/trend/tavily_search.it.py` | Ricerca ed estrazione Tavily | `python3 common/trend/tavily_search.it.py --mode search --query "..."` |
| Musica | `common/musica/master_audio.it.py` | Masterizza un brano in WAV PCM 24 bit | `python3 common/musica/master_audio.it.py -i in.wav -o out.wav` |
| Musica | `common/musica/transcribe_audio.it.py` | Trascrive audio con timestamp per parola | `python3 common/musica/transcribe_audio.it.py -i in.wav -o out.json` |
| Musica | `common/musica/render_lyric_video.it.py` | Crea un lyric video (16:9 / 9:16 / 1:1) | `python3 common/musica/render_lyric_video.it.py --audio a.wav --lyrics l.srt` |
| Fisco | `common/fisco/simulazione_royalty_2026.it.py` | Simula IRPEF e addizionali su redditi extra (senza P.IVA) | `python3 common/fisco/simulazione_royalty_2026.it.py --lordi 1000 3000` |
| Fisco | `common/fisco/simulazione_piva_ordinaria_2026.it.py` | Confronta netto con e senza P.IVA ordinaria italiana | `python3 common/fisco/simulazione_piva_ordinaria_2026.it.py --utili 3000 5000` |
| Grok | `optimization/grok/config/audit_grokbot.it.py` | Audit in sola lettura di bot, skill, ambiente, repo git | `python3 optimization/grok/config/audit_grokbot.it.py --json` |
| OpenBot | `optimization/openbot/scripts/monitoraggio_token/monitoraggio_token.it.py` | Monitoraggio giornaliero consumi token | `python3 .../monitoraggio_token.it.py` |
| OpenBot | `optimization/openbot/scripts/activepieces/activepieces.it.py` | Ottimizzazione flussi Activepieces | `python3 .../activepieces.it.py` |
| OpenBot | `optimization/openbot/scripts/agno/agno-memory.it.py` | Memoria Mem0 + schema prompt | `python3 .../agno-memory.it.py` |
| OpenBot | `optimization/openbot/scripts/hermes/skills-patterns.it.py` | Estrae pattern ricorrenti da prompt | `python3 .../skills-patterns.it.py` |
| OpenBot | `optimization/openbot/scripts/langgraph/chain-redesign.it.py` | Ridisegna catene agenti in DAG | `python3 .../chain-redesign.it.py` |
| OpenBot | `optimization/openbot/scripts/openclaw/openclaw.it.py` | Indirizza intenti chat agli handler | `python3 .../openclaw.it.py` |
| OpenBot | `optimization/openbot/scripts/pydantic-ai/schemas.it.py` | Schemi tipizzati per prompt / usage | `python3 .../schemas.it.py` |
| OpenBot | `optimization/openbot/scripts/smolagents/smolagents.it.py` | Ottimizzazione / compattazione prompt | `python3 .../smolagents.it.py` |
| OpenBot | `optimization/openbot/scripts/triage_jira/triage_jira.it.py` | Triage rapido issue Jira MYP | `python3 .../triage_jira.it.py` |
| OpenBot | `optimization/openbot/scripts/modal-embed-memories.it.py` | Rigenera embedding memorie in sidecar JSON | `python3 .../modal-embed-memories.it.py` |
| OpenBot | `optimization/openbot/scripts/modal_embedding_integration.it.py` | Salva / cerca embedding memorie (Modal + cosinus) | `python3 .../modal_embedding_integration.it.py` |
| OpenBot | `optimization/openbot/skill/report-consumi-agenti/scripts/usage_report.it.py` | Report utilizzo agenti | `python3 .../usage_report.it.py` |
| Comune | `common/prompt_audit_periodic.it.py` | Audit periodico di dimensione di prompt/AGENTS.md (caratteri, token stimati) | `python3 common/prompt_audit_periodic.it.py --help` |
| Condivisi | `common/cli_wrap.it.py` | Modulo wrapper CLI (risoluzione binari, codici uscita, timeout) | importato da altri script |
| Condivisi | `common/openbot_io.it.py` | Modulo I/O condiviso (CSV sicuro, scrittura atomica) | importato da altri script |

## 5. Catalogo skill — scarica, installa, usa

151 skill riutilizzabili OpenBot / Grok, ciascuna in `optimization/openbot/skill/<slug>/` (o `optimization/grok/skills/`). Ogni cartella skill ha `SKILL.<lang>.md` (6 lingue) e una guida in `docs/skill-<slug>.md`. La documentazione degli script in `optimization/openbot/scripts/<slug>/` usa `README.<lang>.md` (non sono skill).

Installa una skill:

```bash
cp -r optimization/openbot/skill/<slug>/ <spazio-lavoro-agente/>
# poi leggi SKILL.<lang>.md e segui i passi
```

Tabella completa skill: `optimization/openbot/skill/README.md` (nome, percorso, cosa fa, quando usarla).

## 6. Come usare uno script

```bash
python3 <script> --help          # mostra le opzioni (dove supportato)
python3 <script> <argomenti>     # eseguilo
```

Gli script leggono i segreti solo da variabili d'ambiente o da un `.env` locale (mai dal repo). Codici di uscita: 0 ok, 1 errore, 2 argomenti non validi, 124 timeout.

## 7. Come usare una skill

1. Copia la cartella skill `optimization/openbot/skill/<slug>/` (o `optimization/grok/skills/<slug>/`) nello spazio di lavoro del tuo agente.
2. Leggi `SKILL.<lang>.md` (default `en`) e segui i passi in ordine.
3. Adatta i riferimenti al tuo contesto (utenti, servizi, nomi).
4. Opzionalmente chiedi a un agente: "usa la skill `<slug>` per questo compito".

## 8. Documentazione dettagliata (docs/)

Ogni script e skill ha un file dettagliato per un essere umano in `docs/`:
- script: `docs/<nome>.md` — scopo, benefici, dipendenze, come usarlo, quando usarlo, esempi, codici di uscita.
- skill: `docs/skill-<slug>.md` — scopo, quando usarla, come usarla, esempio.

Leggi la tabella skill per i link: `optimization/openbot/skill/README.md`.

## Variabili d'ambiente (solo i nomi; i valori vanno in env o `.env`, mai nel repo)

`YT_CLIENT_SECRETS_FILE`, `YT_TOKEN_FILE`, `YT_API_KEY`, `IG_ACCESS_TOKEN`, `IG_BUSINESS_ACCOUNT_ID`, `IG_GRAPH_VERSION`, `IG_GRAPH_BASE`, `TIKTOK_ACCESS_TOKEN`, `TIKTOK_API_BASE`, `TIKTOK_PRIVACY_LEVEL`, `SOCIAL_QUEUE_FILE`, `YOUTUBE_API_KEY`, `GITHUB_TOKEN`, `GH_TOKEN`, `COLLECT_USER_AGENT`, `AGENT_DATA_DIR`, `AUDIT_*`, `OPENROUTER_API_KEY`, `GEMINI_API_KEY`, `GROQ_API_KEY`, `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`, `AI_GATEWAY_API_KEY`, `VERCEL_OIDC_TOKEN`, `OVH_AI_ENDPOINTS_ACCESS_TOKEN`, `TAVILY_API_KEY`, `CONTEXT7_API_KEY`, `DOCLING_BIN`, `OPENBOT_DB`, `RELIABILITY_DAYS`.

## Sicurezza

- Nessun token hardcoded: solo variabili d'ambiente o `--env-file`.
- I token sono mascherati negli errori.
- `.env`, token, coda e file di lock sono esclusi da git.
- Le pubblicazioni sono reali: usa `--dry-run` per provare.

## Supporta il progetto

openbot-scripts è gratuito e open source. Se ti fa risparmiare tempo, un caffè piccolo aiuta a mantenere script e skill: [ko-fi.com/imeriosp](https://ko-fi.com/imeriosp).

- Ko-fi va bene per una donazione una tantum o mensile; l'alternativa è [PayPal.Me](https://www.paypal.me/ispagnuolo). Il pulsante **Sponsor** di GitHub legge gli stessi link da `.github/FUNDING.yml`.
- Le donazioni passano da quelle piattaforme, con i loro termini: questo repository non vede né conserva i tuoi dati di pagamento.
