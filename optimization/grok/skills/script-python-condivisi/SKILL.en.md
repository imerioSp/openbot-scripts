---
name: "Script Python condivisi"
description: "Use it before performing a repetitive activity or when creating a Python script: first look for existing scripts (free_llm.en.py, duckdb_query.en.py, docling_convert.en.py, context7_docs.en.py, markitdown_convert.en.py, tavily_search.en.py, transcribe_audio.en.py), make new scripts generic and version them in the shared scripts repository."
---
# When to use a Python script

Use a Python script instead of repeating manual steps for repetitive activities: periodic checks, calculations, SQL analysis on CSV/JSON/Parquet, PDF/document conversions, audio mastering, transcriptions, video generation, reports, free model calls, web searches/extractions and API reads or synchronizations.

## Steps

1. **First check if a script already exists.**
   - Check the shared scripts repository (local clone or remote read) and verify if it already covers the work or if adding a parameter is enough.
   - **Free LLM models (`llm/free_llm.en.py`):**
     - `--provider openrouter` (env `OPENROUTER_API_KEY`): starts from a free model and applies **automatic fallback on 429/5xx and empty responses** towards other free models in the chain, up to `openrouter/free`.
     - `--provider ovh`: anonymous EU tier, no API key, useful as emergency fallback for short public texts.
     - `--provider groq` (env `GROQ_API_KEY`).
     - `--provider cloudflare` (env `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID`): Cloudflare Workers AI.
     - `--provider vercel` (env `AI_GATEWAY_API_KEY` or `VERCEL_OIDC_TOKEN`): Vercel AI Gateway.
     - `--provider gemini` (env `GEMINI_API_KEY`).
     - **Privacy:** use external free tiers **only on non-private and non-sensitive data** (never fiscal or personal data).
   - **Web searches and library documentation:**
     - For web searches/extractions use a search connector, or `trend/tavily_search.en.py`, `trend/collect_public_feeds.en.py`, `docs/trafilatura_extract.en.py`.
     - For updated documentation of public libraries/frameworks use a documentation connector or `docs/context7_docs.en.py` (works without key on public API).
   - **Documents and PDF:**
     - Use `docs/markitdown_convert.en.py` for HTML, DOCX, XLSX and simple PDFs.
     - Use `docs/docling_convert.en.py` when the PDF contains **complex tables** to extract faithfully in Markdown or JSON.
   - **Data analysis on CSV/JSON/Parquet:**
     - Use `data/duckdb_query.en.py` (`--input`, `--query` or `--sql-file`, `--format table|json|csv`) for fast SQL aggregations.
   - **Audio transcription:** use `musica/transcribe_audio.en.py`; with `--backend groq` (env `GROQ_API_KEY`) transcription is much faster than local CPU.
   - If a useful script already exists, reuse or extend it instead of writing a duplicate.

2. **Design the script to be reusable.**
   - Accept input, paths and options from command line (`argparse`) and support `--dry-run` when it performs external actions or modifications.
   - Do not hardcode paths of a single project, nor rigid filenames, nor API keys or credentials in code: read secrets only from environment variables.
   - Place the script in the most suitable thematic folder of the repository (e.g. `llm/`, `data/`, `docs/`, `musica/`, `trend/`, `fisco/`, `seo/`, `qa/`).

3. **Verify before versioning.**
   - Run `python3 -m py_compile` and a unit or smoke test in `tests/`.
   - Check with `git diff` that there are no tokens, passwords, temporary files, personal/fiscal data or heavy outputs.

4. **Version for future use.**
   - Update `README.md` with a clear line (what the script does and example command).
   - Commit with a clear message. Push and any visibility change remain subject to owner approval rules.
   - Do not push secrets, large binary files or personal/fiscal data.
