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
| Script Python | `nome.py` (italiano, retrocompatibile) | `nome.en.py`, `nome.fr.py`, `nome.es.py`, `nome.de.py`, `nome.pt.py` |
| Skill | `SKILL.it.md` | `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md` |
| README / docs | `README.md` (default EN) | `README.en.md`, `README.it.md`, `README.fr.md`, `README.es.md`, `README.de.md`, `README.pt.md` |

Per usare una lingua, copia solo i file con quel suffisso (più i moduli condivisi `common/openbot_io.py` e `common/cli_wrap.py` se uno script li richiede):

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
| LLM | `common/llm/free_llm.py` | Chiama un LLM gratuito (OpenRouter, Gemini, Groq, Cloudflare, Vercel, OVH) da CLI | `python3 common/llm/free_llm.py --provider openrouter --prompt "..."` |
| LLM | `common/llm/headroom_compress.py` | Comprime log / JSON / testo per ridurre i token | `python3 common/llm/headroom_compress.py file.log --stats` |
| Docs | `common/docs/trafilatura_extract.py` | Estrae il testo principale da URL / file HTML / stdin | `python3 common/docs/trafilatura_extract.py --url https://example.com` |
| Docs | `common/docs/normattiva_md.py` | Converte leggi italiane (XML Akoma Ntoso / normattiva.it) in Markdown | `python3 common/docs/normattiva_md.py --input legge.xml --output legge.md` |
| Docs | `common/docs/markitdown_convert.py` | Converte PDF / DOCX / XLSX / HTML / CSV in Markdown | `python3 common/docs/markitdown_convert.py doc.pdf --output doc.md` |
| Docs | `common/docs/docling_convert.py` | Converte PDF con tabelle complesse in Markdown o JSON | `python3 common/docs/docling_convert.py tabella.pdf --format json` |
| Docs | `common/docs/context7_docs.py` | Scarica doc aggiornate di una libreria pubblica da Context7 | `python3 common/docs/context7_docs.py --library zod --topic schema` |
| Dati | `common/data/duckdb_query.py` | Esegue query DuckDB SQL su CSV / JSON / Parquet | `python3 common/data/duckdb_query.py --input d.csv --query "SELECT * FROM input"` |
| SEO | `common/seo/seo_audit.py` | Audit tecnico SEO + GEO di un sito | `python3 common/seo/seo_audit.py https://example.com` |
| SEO | `common/seo/siteone_crawler.py` | Esegue crawl e analisi di un sito | `python3 common/seo/siteone_crawler.py https://example.com` |
| SEO | `common/seo/lighthouse_audit.py` | Audit Lighthouse di una pagina | `python3 common/seo/lighthouse_audit.py https://example.com` |
| QA | `common/qa/axe_audit.py` | Audit accessibilità WCAG con axe-core | `python3 common/qa/axe_audit.py https://example.com` |
| Social | `common/social_api.py` | Pubblica / gestisce YouTube, Instagram, TikTok | `python3 common/social_api.py youtube status VIDEO_ID` |
| Trend | `common/trend/youtube_trends.py` | Cerca video e suggerimenti YouTube | `python3 common/trend/youtube_trends.py suggest "query"` |
| Trend | `common/trend/google_trends.py` | Confronta l'interesse di ricerca tra keyword | `python3 common/trend/google_trends.py ...` |
| Trend | `common/trend/collect_public_feeds.py` | Raccoglie Hacker News / GitHub / Reddit / feed RSS | `python3 common/trend/collect_public_feeds.py --days 1` |
| Trend | `common/trend/tavily_search.py` | Ricerca ed estrazione Tavily | `python3 common/trend/tavily_search.py --mode search --query "..."` |
| Musica | `common/musica/master_audio.py` | Masterizza un brano in WAV PCM 24 bit | `python3 common/musica/master_audio.py -i in.wav -o out.wav` |
| Musica | `common/musica/transcribe_audio.py` | Trascrive audio con timestamp per parola | `python3 common/musica/transcribe_audio.py -i in.wav -o out.json` |
| Musica | `common/musica/render_lyric_video.py` | Crea un lyric video (16:9 / 9:16 / 1:1) | `python3 common/musica/render_lyric_video.py --audio a.wav --lyrics l.srt` |
| Fisco | `common/fisco/simulazione_royalty_2026.py` | Simula IRPEF e addizionali su redditi extra (senza P.IVA) | `python3 common/fisco/simulazione_royalty_2026.py --lordi 1000 3000` |
| Fisco | `common/fisco/simulazione_piva_ordinaria_2026.py` | Confronta netto con e senza P.IVA ordinaria italiana | `python3 common/fisco/simulazione_piva_ordinaria_2026.py --utili 3000 5000` |
| Grok | `optimization/grok/config/audit_grokbot.py` | Audit in sola lettura di bot, skill, ambiente, repo git | `python3 optimization/grok/config/audit_grokbot.py --json` |
| OpenBot | `optimization/openbot/scripts/monitoraggio_token/monitoraggio_token.py` | Monitoraggio giornaliero consumi token | `python3 .../monitoraggio_token.py` |
| OpenBot | `optimization/openbot/scripts/activepieces/activepieces.py` | Ottimizzazione flussi Activepieces | `python3 .../activepieces.py` |
| OpenBot | `optimization/openbot/scripts/agno/agno-memory.py` | Memoria Mem0 + schema prompt | `python3 .../agno-memory.py` |
| OpenBot | `optimization/openbot/scripts/hermes/skills-patterns.py` | Estrae pattern ricorrenti da prompt | `python3 .../skills-patterns.py` |
| OpenBot | `optimization/openbot/scripts/langgraph/chain-redesign.py` | Ridisegna catene agenti in DAG | `python3 .../chain-redesign.py` |
| OpenBot | `optimization/openbot/scripts/openclaw/openclaw.py` | Indirizza intenti chat agli handler | `python3 .../openclaw.py` |
| OpenBot | `optimization/openbot/scripts/pydantic-ai/schemas.py` | Schemi tipizzati per prompt / usage | `python3 .../schemas.py` |
| OpenBot | `optimization/openbot/scripts/smolagents/smolagents.py` | Ottimizzazione / compattazione prompt | `python3 .../smolagents.py` |
| OpenBot | `optimization/openbot/scripts/triage_jira/triage_jira.py` | Triage rapido issue Jira MYP | `python3 .../triage_jira.py` |
| OpenBot | `optimization/openbot/scripts/modal-embed-memories.py` | Rigenera embedding memorie in sidecar JSON | `python3 .../modal-embed-memories.py` |
| OpenBot | `optimization/openbot/scripts/modal_embedding_integration.py` | Salva / cerca embedding memorie (Modal + cosinus) | `python3 .../modal_embedding_integration.py` |
| OpenBot | `optimization/openbot/skill/report-consumi-agenti/scripts/usage_report.py` | Report utilizzo agenti | `python3 .../usage_report.py` |
| Comune | `common/prompt_audit_periodic.py` | Audit periodico di dimensione di prompt/AGENTS.md (caratteri, token stimati) | `python3 common/prompt_audit_periodic.py --help` |
| Condivisi | `common/cli_wrap.py` | Modulo wrapper CLI (risoluzione binari, codici uscita, timeout) | importato da altri script |
| Condivisi | `common/openbot_io.py` | Modulo I/O condiviso (CSV sicuro, scrittura atomica) | importato da altri script |

## 5. Catalogo skill — scarica, installa, usa

148 skill riutilizzabili OpenBot / Grok, ciascuna in `optimization/openbot/skill/<slug>/` (o `optimization/grok/skills/`). Ogni cartella skill ha `SKILL.<lang>.md` (6 lingue) e una guida in `docs/skill-<slug>.md`. La documentazione degli script in `optimization/openbot/scripts/<slug>/` usa `README.<lang>.md` (non sono skill).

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
