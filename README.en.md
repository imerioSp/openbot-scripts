# openbot-scripts

Reusable CLI scripts and OpenBot / Grok skills. Installable per language — **default: English**.

## 1. Get the repo

```bash
git clone https://github.com/imerioSp/openbot-scripts.git
cd openbot-scripts
```

## 2. Install

```bash
# Linux/macOS
python3 -m venv .venv && source .venv/bin/activate
python3 -m pip install -e .            # base: requests
python3 -m pip install -e ".[all]"     # all extras (optional)
```

```powershell
# Windows
py -m venv .venv; .venv\Scripts\Activate.ps1
py -m pip install -e ".[all]"
```

Requires Python 3.10+. You can also run scripts without installing: `python3 <script> --help` (just `pip install requests`).

## 3. Choose a language (default: English)

Files are published per language with a suffix. Default language = English (`en`).

| What | Canonical / default | Other languages |
|---|---|---|
| Python scripts | `nome.py` (Italian, backward compatible) | `nome.en.py`, `nome.fr.py`, `nome.es.py`, `nome.de.py`, `nome.pt.py` |
| Skills | `SKILL.it.md` | `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md` |
| README / docs | `README.md` (default EN) | `README.en.md`, `README.it.md`, `README.fr.md`, `README.es.md`, `README.de.md`, `README.pt.md` |

To use a language, copy only the files with that suffix (plus shared modules `common/openbot_io.py`, `common/cli_wrap.py` if a script needs them):

```bash
# Example: use French skill files
cp optimization/openbot/skill/<slug>/SKILL.fr.md <target>/
```

```bash
# Example: use English script files
cp common/llm/free_llm.en.py <target>/
```

Full convention: `i18n/README.md`. Scripts keep identical behaviour and CLI parameters in every language; only user-facing text changes. Logic, JSON keys, env-var names, tool/agent/variable names and path are never translated.

## 4. Script catalog — download, install, use

Each row: script, what it does, quick install/use command. Full details (benefits, how, when, exit codes) are in `docs/<name>.md`.

| Area | Script | What it does | Quick use |
|---|---|---|---|
| LLM | `common/llm/free_llm.py` | Call a free LLM (OpenRouter, Gemini, Groq, Cloudflare, Vercel, OVH) from the CLI | `python3 common/llm/free_llm.py --provider openrouter --prompt "..."` |
| LLM | `common/llm/headroom_compress.py` | Compress logs / JSON / text to reduce tokens | `python3 common/llm/headroom_compress.py file.log --stats` |
| Docs | `common/docs/trafilatura_extract.py` | Extract main text from a URL / HTML file / stdin | `python3 common/docs/trafilatura_extract.py --url https://example.com` |
| Docs | `common/docs/normattiva_md.py` | Convert Italian laws (Akoma Ntoso XML / normattiva.it) to Markdown | `python3 common/docs/normattiva_md.py --input legge.xml --output legge.md` |
| Docs | `common/docs/markitdown_convert.py` | Convert PDF / DOCX / XLSX / HTML / CSV to Markdown | `python3 common/docs/markitdown_convert.py doc.pdf --output doc.md` |
| Docs | `common/docs/docling_convert.py` | Convert PDFs with complex tables to Markdown or JSON | `python3 common/docs/docling_convert.py tabella.pdf --format json` |
| Docs | `common/docs/context7_docs.py` | Download up-to-date docs for a public library from Context7 | `python3 common/docs/context7_docs.py --library zod --topic schema` |
| Data | `common/data/duckdb_query.py` | Run DuckDB SQL on CSV / JSON / Parquet files | `python3 common/data/duckdb_query.py --input d.csv --query "SELECT * FROM input"` |
| SEO | `common/seo/seo_audit.py` | Technical SEO + GEO audit of a site | `python3 common/seo/seo_audit.py https://example.com` |
| SEO | `common/seo/siteone_crawler.py` | Crawl and analyze a site | `python3 common/seo/siteone_crawler.py https://example.com` |
| SEO | `common/seo/lighthouse_audit.py` | Lighthouse audit of a page | `python3 common/seo/lighthouse_audit.py https://example.com` |
| QA | `common/qa/axe_audit.py` | WCAG accessibility audit with axe-core | `python3 common/qa/axe_audit.py https://example.com` |
| Social | `common/social_api.py` | Post / manage YouTube, Instagram, TikTok | `python3 common/social_api.py youtube status VIDEO_ID` |
| Trend | `common/trend/youtube_trends.py` | Search YouTube videos and suggestions | `python3 common/trend/youtube_trends.py suggest "query"` |
| Trend | `common/trend/google_trends.py` | Compare search interest across keywords | `python3 common/trend/google_trends.py ...` |
| Trend | `common/trend/collect_public_feeds.py` | Collect Hacker News / GitHub / Reddit / RSS feeds | `python3 common/trend/collect_public_feeds.py --days 1` |
| Trend | `common/trend/tavily_search.py` | Tavily web search and extract | `python3 common/trend/tavily_search.py --mode search --query "..."` |
| Musica | `common/musica/master_audio.py` | Master a track to 24-bit WAV PCM | `python3 common/musica/master_audio.py -i in.wav -o out.wav` |
| Musica | `common/musica/transcribe_audio.py` | Transcribe audio with per-word timestamps | `python3 common/musica/transcribe_audio.py -i in.wav -o out.json` |
| Musica | `common/musica/render_lyric_video.py` | Build a lyric video (16:9 / 9:16 / 1:1) | `python3 common/musica/render_lyric_video.py --audio a.wav --lyrics l.srt` |
| Fisco | `common/fisco/simulazione_royalty_2026.py` | Simulate IRPEF + surtaxes on extra income (no VAT no.) | `python3 common/fisco/simulazione_royalty_2026.py --lordi 1000 3000` |
| Fisco | `common/fisco/simulazione_piva_ordinaria_2026.py` | Compare net with / without ordinary Italian VAT no. | `python3 common/fisco/simulazione_piva_ordinaria_2026.py --utili 3000 5000` |
| Grok | `optimization/grok/config/audit_grokbot.py` | Read-only audit of bots, skills, env, git repo | `python3 optimization/grok/config/audit_grokbot.py --json` |
| OpenBot | `optimization/openbot/scripts/monitoraggio_token/monitoraggio_token.py` | Daily token usage monitoring | `python3 .../monitoraggio_token.py` |
| OpenBot | `optimization/openbot/scripts/activepieces/activepieces.py` | Activepieces flow optimization | `python3 .../activepieces.py` |
| OpenBot | `optimization/openbot/scripts/agno/agno-memory.py` | Mem0 memory + prompt schema | `python3 .../agno-memory.py` |
| OpenBot | `optimization/openbot/scripts/hermes/skills-patterns.py` | Extract recurring prompt patterns | `python3 .../skills-patterns.py` |
| OpenBot | `optimization/openbot/scripts/langgraph/chain-redesign.py` | Redesign agent chains as DAG | `python3 .../chain-redesign.py` |
| OpenBot | `optimization/openbot/scripts/openclaw/openclaw.py` | Route chat intents to handlers | `python3 .../openclaw.py` |
| OpenBot | `optimization/openbot/scripts/pydantic-ai/schemas.py` | Typed schemas for prompts / usage | `python3 .../schemas.py` |
| OpenBot | `optimization/openbot/scripts/smolagents/smolagents.py` | Prompt optimization / compaction | `python3 .../smolagents.py` |
| OpenBot | `optimization/openbot/scripts/triage_jira/triage_jira.py` | Fast triage of MYP Jira issues | `python3 .../triage_jira.py` |
| OpenBot | `optimization/openbot/scripts/modal-embed-memories.py` | Regenerate memory embeddings to sidecar JSON | `python3 .../modal-embed-memories.py` |
| OpenBot | `optimization/openbot/scripts/modal_embedding_integration.py` | Save / search memory embeddings (Modal + cosine) | `python3 .../modal_embedding_integration.py` |
| OpenBot | `optimization/openbot/skill/report-consumi-agenti/scripts/usage_report.py` | Agent usage report | `python3 .../usage_report.py` |
| Common | `common/prompt_audit_periodic.py` | Periodic audit of prompt/AGENTS.md size (chars, estimated tokens) | `python3 common/prompt_audit_periodic.py --help` |
| Shared | `common/cli_wrap.py` | CLI wrapper module (binary resolution, exit codes, timeout) | imported by other scripts |
| Shared | `common/openbot_io.py` | Shared I/O module (safe CSV, atomic write) | imported by other scripts |

## 5. Skill catalog — download, install, use

148 reusable OpenBot / Grok skills, each in `optimization/openbot/skill/<slug>/` (or `optimization/grok/skills/`). Every skill folder has `SKILL.<lang>.md` (6 languages) and a guide in `docs/skill-<slug>.md`. Script documentation in `optimization/openbot/scripts/<slug>/` uses `README.<lang>.md` instead (not skills).

Install a skill:

```bash
cp -r optimization/openbot/skill/<slug>/ <target-workspace>/
# then read SKILL.<lang>.md and follow the steps
```

Full skill table: `optimization/openbot/skill/README.md` (name, path, what it does, when to use it).

## 6. How to use a script

```bash
python3 <script> --help          # shows options (where supported)
python3 <script> <args>          # run it
```

Scripts read secrets only from environment variables or a local `.env` (never from the repo). Exit codes: 0 ok, 1 error, 2 invalid args, 124 timeout.

## 7. How to use a skill

1. Copy the skill folder `optimization/openbot/skill/<slug>/` (or `optimization/grok/skills/<slug>/`) into your agent workspace.
2. Read `SKILL.<lang>.md` (default `en`) and follow the steps in order.
3. Adapt references to your context (users, services, names).
4. Optionally ask an agent: "use the skill `<slug>` for this task".

## 8. Detailed documentation (docs/)

Every script and skill has a detailed human-readable file in `docs/`:
- scripts: `docs/<name>.md` — purpose, benefits, dependencies, how to use, when to use, examples, exit codes.
- skills: `docs/skill-<slug>.md` — purpose, when to use, how to use, example.

Read the skill table for links: `optimization/openbot/skill/README.md`.

## Environment variables (names only; values in env or `.env`, never in the repo)

`YT_CLIENT_SECRETS_FILE`, `YT_TOKEN_FILE`, `YT_API_KEY`, `IG_ACCESS_TOKEN`, `IG_BUSINESS_ACCOUNT_ID`, `IG_GRAPH_VERSION`, `IG_GRAPH_BASE`, `TIKTOK_ACCESS_TOKEN`, `TIKTOK_API_BASE`, `TIKTOK_PRIVACY_LEVEL`, `SOCIAL_QUEUE_FILE`, `YOUTUBE_API_KEY`, `GITHUB_TOKEN`, `GH_TOKEN`, `COLLECT_USER_AGENT`, `AGENT_DATA_DIR`, `AUDIT_*`, `OPENROUTER_API_KEY`, `GEMINI_API_KEY`, `GROQ_API_KEY`, `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`, `AI_GATEWAY_API_KEY`, `VERCEL_OIDC_TOKEN`, `OVH_AI_ENDPOINTS_ACCESS_TOKEN`, `TAVILY_API_KEY`, `CONTEXT7_API_KEY`, `DOCLING_BIN`, `OPENBOT_DB`, `RELIABILITY_DAYS`.

## Security

- No hardcoded tokens: env vars or `--env-file` only.
- Tokens are masked in errors.
- `.env`, tokens, queue and lock files are excluded from git.
- Publications are real: use `--dry-run` to try.
