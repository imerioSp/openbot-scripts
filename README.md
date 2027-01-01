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
| Python scripts | `nome.it.py` (Italian, canonical: covered by tests) | `nome.en.py`, `nome.fr.py`, `nome.es.py`, `nome.de.py`, `nome.pt.py` |
| Skills | `SKILL.it.md` | `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md` |
| README / docs | `README.md` (default EN) | `README.en.md`, `README.it.md`, `README.fr.md`, `README.es.md`, `README.de.md`, `README.pt.md` |

To use a language, copy only the files with that suffix (plus shared modules `common/openbot_io.en.py`, `common/cli_wrap.en.py` if a script needs them):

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
| LLM | `common/llm/free_llm.en.py` | Call a free LLM (OpenRouter, Gemini, Groq, Cloudflare, Vercel, OVH) from the CLI | `python3 common/llm/free_llm.en.py --provider openrouter --prompt "..."` |
| LLM | `common/llm/headroom_compress.en.py` | Compress logs / JSON / text to reduce tokens | `python3 common/llm/headroom_compress.en.py file.log --stats` |
| Docs | `common/docs/trafilatura_extract.en.py` | Extract main text from a URL / HTML file / stdin | `python3 common/docs/trafilatura_extract.en.py --url https://example.com` |
| Docs | `common/docs/normattiva_md.en.py` | Convert Italian laws (Akoma Ntoso XML / normattiva.it) to Markdown | `python3 common/docs/normattiva_md.en.py --input legge.xml --output legge.md` |
| Docs | `common/docs/markitdown_convert.en.py` | Convert PDF / DOCX / XLSX / HTML / CSV to Markdown | `python3 common/docs/markitdown_convert.en.py doc.pdf --output doc.md` |
| Docs | `common/docs/docling_convert.en.py` | Convert PDFs with complex tables to Markdown or JSON | `python3 common/docs/docling_convert.en.py tabella.pdf --format json` |
| Docs | `common/docs/context7_docs.en.py` | Download up-to-date docs for a public library from Context7 | `python3 common/docs/context7_docs.en.py --library zod --topic schema` |
| Data | `common/data/duckdb_query.en.py` | Run DuckDB SQL on CSV / JSON / Parquet files | `python3 common/data/duckdb_query.en.py --input d.csv --query "SELECT * FROM input"` |
| SEO | `common/seo/seo_audit.en.py` | Technical SEO + GEO audit of a site | `python3 common/seo/seo_audit.en.py https://example.com` |
| SEO | `common/seo/siteone_crawler.en.py` | Crawl and analyze a site | `python3 common/seo/siteone_crawler.en.py https://example.com` |
| SEO | `common/seo/lighthouse_audit.en.py` | Lighthouse audit of a page | `python3 common/seo/lighthouse_audit.en.py https://example.com` |
| QA | `common/qa/axe_audit.en.py` | WCAG accessibility audit with axe-core | `python3 common/qa/axe_audit.en.py https://example.com` |
| Social | `common/social_api.en.py` | Post / manage YouTube, Instagram, TikTok | `python3 common/social_api.en.py youtube status VIDEO_ID` |
| Trend | `common/trend/youtube_trends.en.py` | Search YouTube videos and suggestions | `python3 common/trend/youtube_trends.en.py suggest "query"` |
| Trend | `common/trend/google_trends.en.py` | Compare search interest across keywords | `python3 common/trend/google_trends.en.py ...` |
| Trend | `common/trend/collect_public_feeds.en.py` | Collect Hacker News / GitHub / Reddit / RSS feeds | `python3 common/trend/collect_public_feeds.en.py --days 1` |
| Trend | `common/trend/tavily_search.en.py` | Tavily web search and extract | `python3 common/trend/tavily_search.en.py --mode search --query "..."` |
| Musica | `common/musica/master_audio.en.py` | Master a track to 24-bit WAV PCM | `python3 common/musica/master_audio.en.py -i in.wav -o out.wav` |
| Musica | `common/musica/transcribe_audio.en.py` | Transcribe audio with per-word timestamps | `python3 common/musica/transcribe_audio.en.py -i in.wav -o out.json` |
| Musica | `common/musica/render_lyric_video.en.py` | Build a lyric video (16:9 / 9:16 / 1:1) | `python3 common/musica/render_lyric_video.en.py --audio a.wav --lyrics l.srt` |
| Fisco | `common/fisco/simulazione_royalty_2026.en.py` | Simulate IRPEF + surtaxes on extra income (no VAT no.) | `python3 common/fisco/simulazione_royalty_2026.en.py --lordi 1000 3000` |
| Fisco | `common/fisco/simulazione_piva_ordinaria_2026.en.py` | Compare net with / without ordinary Italian VAT no. | `python3 common/fisco/simulazione_piva_ordinaria_2026.en.py --utili 3000 5000` |
| Grok | `optimization/grok/config/audit_grokbot.en.py` | Read-only audit of bots, skills, env, git repo | `python3 optimization/grok/config/audit_grokbot.en.py --json` |
| OpenBot | `optimization/openbot/scripts/monitoraggio_token/monitoraggio_token.en.py` | Daily token usage monitoring | `python3 .../monitoraggio_token.en.py` |
| OpenBot | `optimization/openbot/scripts/activepieces/activepieces.en.py` | Activepieces flow optimization | `python3 .../activepieces.en.py` |
| OpenBot | `optimization/openbot/scripts/agno/agno-memory.en.py` | Mem0 memory + prompt schema | `python3 .../agno-memory.en.py` |
| OpenBot | `optimization/openbot/scripts/hermes/skills-patterns.en.py` | Extract recurring prompt patterns | `python3 .../skills-patterns.en.py` |
| OpenBot | `optimization/openbot/scripts/langgraph/chain-redesign.en.py` | Redesign agent chains as DAG | `python3 .../chain-redesign.en.py` |
| OpenBot | `optimization/openbot/scripts/openclaw/openclaw.en.py` | Route chat intents to handlers | `python3 .../openclaw.en.py` |
| OpenBot | `optimization/openbot/scripts/pydantic-ai/schemas.en.py` | Typed schemas for prompts / usage | `python3 .../schemas.en.py` |
| OpenBot | `optimization/openbot/scripts/smolagents/smolagents.en.py` | Prompt optimization / compaction | `python3 .../smolagents.en.py` |
| OpenBot | `optimization/openbot/scripts/triage_jira/triage_jira.en.py` | Fast triage of MYP Jira issues | `python3 .../triage_jira.en.py` |
| OpenBot | `optimization/openbot/scripts/modal-embed-memories.en.py` | Regenerate memory embeddings to sidecar JSON | `python3 .../modal-embed-memories.en.py` |
| OpenBot | `optimization/openbot/scripts/modal_embedding_integration.en.py` | Save / search memory embeddings (Modal + cosine) | `python3 .../modal_embedding_integration.en.py` |
| OpenBot | `optimization/openbot/skill/report-consumi-agenti/scripts/usage_report.en.py` | Agent usage report | `python3 .../usage_report.en.py` |
| Common | `common/prompt_audit_periodic.en.py` | Periodic audit of prompt/AGENTS.md size (chars, estimated tokens) | `python3 common/prompt_audit_periodic.en.py --help` |
| Shared | `common/cli_wrap.en.py` | CLI wrapper module (binary resolution, exit codes, timeout) | imported by other scripts |
| Shared | `common/openbot_io.en.py` | Shared I/O module (safe CSV, atomic write) | imported by other scripts |

## 5. Skill catalog — download, install, use

151 reusable OpenBot / Grok skills, each in `optimization/openbot/skill/<slug>/` (or `optimization/grok/skills/`). Every skill folder has `SKILL.<lang>.md` (6 languages) and a guide in `docs/skill-<slug>.md`. Script documentation in `optimization/openbot/scripts/<slug>/` uses `README.<lang>.md` instead (not skills).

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

### Legacy compatibility shims

For backwards compatibility with existing skills and automations, thin wrapper shims are provided at the original paths (`cli_wrap.py`, `llm/free_llm.py`, `trend/tavily_search.py`, `docs/context7_docs.py`, `data/duckdb_query.py`, `musica/master_audio.py`, `config/audit_grokbot.py`). They delegate directly to the canonical `.it.py` modules under `common/` and `optimization/`.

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

## Support this project

openbot-scripts is free and open source. If it saves you time, a small coffee helps keep the scripts and skills maintained: [ko-fi.com/imeriosp](https://ko-fi.com/imeriosp).

- Ko-fi works one-off or monthly; [PayPal.Me](https://www.paypal.me/ispagnuolo) is the alternative. The GitHub **Sponsor** button reads the same links from `.github/FUNDING.yml`.
- Donations run on those platforms, under their own terms: this repository never sees or stores your payment data.
