---
name: "Geteilte Python-Script"
description: "Nutze sie, bevor du eine wiederkehrende Tätigkeit ausführst oder wenn du ein Python-Script erstellst: suche zuerst existente Script (free_llm.de.py, duckdb_query.de.py, docling_convert.de.py, context7_docs.de.py, markitdown_convert.de.py, tavily_search.de.py, transcribe_audio.de.py), mache neue Script generisch und versioniere sie im Repository der geteilten Script."
---
# Wann ein Python-Script verwenden

Verwende ein Python-Script anstelle manuell wiederholter Schritte für wiederkehrende Tätigkeiten: periodische Kontrollen, Berechnungen, SQL-Analysen auf CSV/JSON/Parquet, PDF/Dokument-Konvertierungen, Audio-Mastering, Transkriptionen, Video-Generierung, Reports, Aufrufe an free-Modelle, Websuchen/-Extraktionen und Lese- oder Sync-Vorgänge über API.

## Schritte

1. **Suche zuerst, ob es schon ein Script gibt.**
   - Prüfe das gemeinsame Script-Repository (lokaler Clone oder Remote-Lesung) und prüfe, ob es die Arbeit bereits abdeckt oder ob es reicht, einen Parameter hinzuzufügen.
   - **Kostenlose LLM-Modelle (`llm/free_llm.de.py`):**
     - `--provider openrouter` (env `OPENROUTER_API_KEY`): startet mit einem free-Modell und wendet einen **automatischen Fallback bei 429/5xx und leeren Antworten** auf die anderen free-Modelle der Kette an, bis `openrouter/free`.
     - `--provider ovh`: anonyme EU-Tier, ohne API key, nützlich als Notfall-Fallback für kurze öffentliche Texte.
     - `--provider groq` (env `GROQ_API_KEY`).
     - `--provider cloudflare` (env `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID`): Cloudflare Workers AI.
     - `--provider vercel` (env `AI_GATEWAY_API_KEY` oder `VERCEL_OIDC_TOKEN`): Vercel AI Gateway.
     - `--provider gemini` (env `GEMINI_API_KEY`).
     - **Datenschutz:** nutze die externen free tier **nur mit nicht privaten und nicht sensiblen Daten** (niemals Steuer- oder Personendaten).
   - **Websuchen und Bibliotheks-Dokumentation:**
     - Für Websuchen/-Extraktionen nutze einen Such-Konnektor oder `trend/tavily_search.de.py`, `trend/collect_public_feeds.de.py`, `docs/trafilatura_extract.de.py`.
     - Für aktuelle Dokumentation öffentlicher Libraries/Frameworks nutze einen Dokumentations-Konnektor oder `docs/context7_docs.de.py` (funktioniert ohne Key über die öffentliche API).
   - **Dokumente und PDF:**
     - Nutze `docs/markitdown_convert.de.py` für HTML, DOCX, XLSX und einfache PDF.
     - Nutze `docs/docling_convert.de.py`, wenn das PDF **komplexe Tabellen** enthält, die treu in Markdown oder JSON extrahiert werden sollen.
   - **Datenanalyse auf CSV/JSON/Parquet:**
     - Nutze `data/duckdb_query.de.py` (`--input`, `--query` oder `--sql-file`, `--format table|json|csv`) für schnelle SQL-Aggregationen.
   - **Audio-Transkription:** nutze `musica/transcribe_audio.de.py`; mit `--backend groq` (env `GROQ_API_KEY`) ist die Transkription viel schneller als die lokale CPU.
   - Wenn es schon ein nützliches Script gibt, wiederverwende oder erweitere es, anstatt ein Duplikat zu schreiben.

2. **Entwirf das Script wiederverwendbar.**
   - Akzeptiere Inputs, Pfade und Optionen von der Kommandozeile (`argparse`) und unterstütze `--dry-run`, wenn externe Aktionen oder Änderungen ausgeführt werden.
   - Keine festen Pfade eines einzelnen Projekts, keine starren Dateinamen, keine API-Keys oder Zugangsdaten im Code: lies Secrets nur aus Umgebungsvariablen.
   - Platziere das Script im passendsten Themenordner des Repositorys (zum Beispiel `llm/`, `data/`, `docs/`, `musica/`, `trend/`, `fisco/`, `seo/`, `qa/`).

3. **Verifiziere vor dem Versionieren.**
   - Führe `python3 -m py_compile` und einen Unit-Test oder Smoke-Test in `tests/` aus.
   - Prüfe mit `git diff`, dass keine Tokens, Passwörter, temporäre Dateien, persönliche/Steuerdaten oder schwerer Output enthalten sind.

4. **Versioniere für zukünftige Nutzung.**
   - Aktualisiere das `README.md` mit einer klaren Zeile (was das Script tut und Beispielkommando).
   - Mache den Commit mit einer klaren Nachricht. Push und jeder Sichtbarkeitswechsel unterliegen weiterhin den Genehmigungsregeln des Eigentümers.
   - Mache keinen Push von Secrets, großen Binärdateien oder persönlichen/Steuerdaten.
