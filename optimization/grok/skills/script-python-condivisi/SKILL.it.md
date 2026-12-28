---
name: "Script Python condivisi"
description: "Usala prima di eseguire un'attività ripetitiva o quando crei uno script Python: cerca prima script esistenti (free_llm.it.py, duckdb_query.it.py, docling_convert.it.py, context7_docs.it.py, markitdown_convert.it.py, tavily_search.it.py, transcribe_audio.it.py), rendi i nuovi script generici e versionali nel repository degli script condivisi."
---
# Quando usare uno script Python

Usa uno script Python invece di ripetere passaggi manuali per attività ripetitive: controlli periodici, calcoli, analisi SQL su CSV/JSON/Parquet, conversioni PDF/documenti, mastering audio, trascrizioni, generazione video, report, chiamate a modelli free, ricerche/estrazioni web e letture o sincronizzazioni da API.

# Passaggi

1. **Cerca prima se esiste già uno script.**
   - Controlla il repository condiviso degli script (clone locale o lettura remota) e verifica se copre già il lavoro o se basta aggiungere un parametro.
   - **Modelli LLM gratuiti (`llm/free_llm.it.py`):**
     - `--provider openrouter` (env `OPENROUTER_API_KEY`): parte da un modello free e applica un **fallback automatico su 429/5xx e su risposte vuote** verso gli altri modelli free della catena, fino a `openrouter/free`.
     - `--provider ovh`: tier anonimo UE, senza API key, utile come fallback d'emergenza per testi brevi pubblici.
     - `--provider groq` (env `GROQ_API_KEY`).
     - `--provider cloudflare` (env `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID`): Cloudflare Workers AI.
     - `--provider vercel` (env `AI_GATEWAY_API_KEY` o `VERCEL_OIDC_TOKEN`): Vercel AI Gateway.
     - `--provider gemini` (env `GEMINI_API_KEY`).
     - **Privacy:** usa i free tier esterni **solo su dati non privati e non sensibili** (mai dati fiscali o personali).
   - **Ricerche web e documentazione librerie:**
     - Per ricerche/estrazioni web usa un connettore di ricerca, oppure `trend/tavily_search.it.py`, `trend/collect_public_feeds.it.py`, `docs/trafilatura_extract.it.py`.
     - Per documentazione aggiornata di librerie/framework pubblici usa un connettore di documentazione oppure `docs/context7_docs.it.py` (funziona senza chiave sull'API pubblica).
   - **Documenti e PDF:**
     - Usa `docs/markitdown_convert.it.py` per HTML, DOCX, XLSX e PDF semplici.
     - Usa `docs/docling_convert.it.py` quando il PDF contiene **tabelle complesse** da estrarre fedelmente in Markdown o JSON.
   - **Analisi dati su CSV/JSON/Parquet:**
     - Usa `data/duckdb_query.it.py` (`--input`, `--query` o `--sql-file`, `--format table|json|csv`) per aggregazioni SQL veloci.
   - **Trascrizione audio:** usa `musica/transcribe_audio.it.py`; con `--backend groq` (env `GROQ_API_KEY`) la trascrizione è molto più rapida della CPU locale.
   - Se esiste già uno script utile, riusalo o estendilo invece di scriverne un duplicato.

2. **Progetta lo script in modo riutilizzabile.**
   - Accetta input, percorsi e opzioni da riga di comando (`argparse`) e supporta `--dry-run` quando esegue azioni esterne o modifiche.
   - Non inserire percorsi fissi di un singolo progetto, né nomi file rigidi, né chiavi API o credenziali nel codice: leggi i segreti solo da variabili d'ambiente.
   - Inserisci lo script nella cartella tematica più adatta del repository (ad esempio `llm/`, `data/`, `docs/`, `musica/`, `trend/`, `fisco/`, `seo/`, `qa/`).

3. **Verifica prima di versionare.**
   - Esegui `python3 -m py_compile` e un test unitario o smoke test in `tests/`.
   - Controlla con `git diff` che non ci siano token, password, file temporanei, dati personali/fiscali o output pesanti.

4. **Versiona per uso futuro.**
   - Aggiorna il `README.md` con una riga chiara (cosa fa lo script e comando di esempio).
   - Fai commit con un messaggio chiaro. Il push e ogni cambio di visibilità restano soggetti alle regole di approvazione del proprietario.
   - Non fare push di segreti, file binari grandi o dati personali/fiscali.
