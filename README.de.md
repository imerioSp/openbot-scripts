# openbot-scripts

Wiederverwendbare CLI-Skripte und OpenBot/Grok-Skills. Pro Sprache installierbar — **Standard: Englisch**.

## 1. Repo klonen

```bash
git clone https://github.com/imerioSp/openbot-scripts.git
cd openbot-scripts
```

## 2. Installieren

```bash
# Linux/macOS
python3 -m venv .venv && source .venv/bin/activate
python3 -m pip install -e .            # base: requests
python3 -m pip install -e ".[all]"     # alle Extras (optional)
```

```powershell
# Windows
py -m venv .venv; .venv\Scripts\Activate.ps1
py -m pip install -e ".[all]"
```

Erfordert Python 3.10+. Sie können Skripte auch ohne Installation ausführen: `python3 <script> --help` (nur `pip install requests`).

## 3. Sprache wählen (Standard: Englisch)

Dateien werden pro Sprache mit einem Suffix veröffentlicht. Standardsprache = Englisch (`en`).

| Was | Kanonisch / Standard | Andere Sprachen |
|---|---|---|
| Python-Skripte | `nome.it.py` (Italienisch, kanonisch: durch Tests abgedeckt) | `nome.en.py`, `nome.fr.py`, `nome.es.py`, `nome.de.py`, `nome.pt.py` |
| Skills | `SKILL.it.md` | `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md` |
| README / Dokumentation | `README.md` (Standard EN) | `README.en.md`, `README.it.md`, `README.fr.md`, `README.es.md`, `README.de.md`, `README.pt.md` |

Um eine Sprache zu verwenden, kopieren Sie nur die Dateien mit diesem Suffix (plus gemeinsame Module `common/openbot_io.de.py`, `common/cli_wrap.de.py`, wenn ein Skript sie benötigt):

```bash
# Beispiel: französische Skill-Dateien verwenden
cp optimization/openbot/skill/<slug>/SKILL.fr.md <target>/
```

```bash
# Beispiel: englische Skript-Dateien verwenden
cp common/llm/free_llm.en.py <target>/
```

Vollständige Konvention: `i18n/README.md`. Skripte behalten in jeder Sprache das identische Verhalten und die identischen CLI-Parameter bei; nur der Nutzertext ändert sich. Logik, JSON-Schlüssel, Umgebungsvariablennamen, Tool-/Agent-/Variablennamen und Pfade werden niemals übersetzt.

## 4. Skriptkatalog — herunterladen, installieren, verwenden

Jede Zeile: Skript, was es tut, schneller Installations-/Verwendungsbefehl. Vollständige Details (Vorteile, wie, wann, Exit-Codes) sind in `docs/<name>.md`.

| Bereich | Skript | Was es tut | Schnelle Verwendung |
|---|---|---|---|
| LLM | `common/llm/free_llm.de.py` | Ruft ein kostenloses LLM (OpenRouter, Gemini, Groq, Cloudflare, Vercel, OVH) über die CLI auf | `python3 common/llm/free_llm.de.py --provider openrouter --prompt "..."` |
| LLM | `common/llm/headroom_compress.de.py` | Komprimiert Logs / JSON / Text zur Reduzierung der Token | `python3 common/llm/headroom_compress.de.py file.log --stats` |
| Dokumentation | `common/docs/trafilatura_extract.de.py` | Extrahiert den Haupttext aus einer URL / HTML-Datei / stdin | `python3 common/docs/trafilatura_extract.de.py --url https://example.com` |
| Dokumentation | `common/docs/normattiva_md.de.py` | Konvertiert italienische Gesetze (Akoma Ntoso XML / normattiva.it) in Markdown | `python3 common/docs/normattiva_md.de.py --input legge.xml --output legge.md` |
| Dokumentation | `common/docs/markitdown_convert.de.py` | Konvertiert PDF / DOCX / XLSX / HTML / CSV in Markdown | `python3 common/docs/markitdown_convert.de.py doc.pdf --output doc.md` |
| Dokumentation | `common/docs/docling_convert.de.py` | Konvertiert PDFs mit komplexen Tabellen in Markdown oder JSON | `python3 common/docs/docling_convert.de.py tabella.pdf --format json` |
| Dokumentation | `common/docs/context7_docs.de.py` | Lädt aktuelle Dokumentation für eine öffentliche Bibliothek von Context7 herunter | `python3 common/docs/context7_docs.de.py --library zod --topic schema` |
| Daten | `common/data/duckdb_query.de.py` | Führt DuckDB-SQL auf CSV / JSON / Parquet-Dateien aus | `python3 common/data/duckdb_query.de.py --input d.csv --query "SELECT * FROM input"` |
| SEO | `common/seo/seo_audit.de.py` | Technisches SEO + GEO-Audit einer Website | `python3 common/seo/seo_audit.de.py https://example.com` |
| SEO | `common/seo/siteone_crawler.de.py` | Crawlt und analysiert eine Website | `python3 common/seo/siteone_crawler.de.py https://example.com` |
| SEO | `common/seo/lighthouse_audit.de.py` | Lighthouse-Audit einer Seite | `python3 common/seo/lighthouse_audit.de.py https://example.com` |
| QA | `common/qa/axe_audit.de.py` | WCAG-Barrierefreiheitsaudit mit axe-core | `python3 common/qa/axe_audit.de.py https://example.com` |
| Social | `common/social_api.de.py` | Postet / verwaltet YouTube, Instagram, TikTok | `python3 common/social_api.de.py youtube status VIDEO_ID` |
| Trend | `common/trend/youtube_trends.de.py` | Durchsucht YouTube-Videos und -Vorschläge | `python3 common/trend/youtube_trends.de.py suggest "query"` |
| Trend | `common/trend/google_trends.de.py` | Vergleicht Suchinteresse über Keywords | `python3 common/trend/google_trends.de.py ...` |
| Trend | `common/trend/collect_public_feeds.de.py` | Sammelt Hacker News / GitHub / Reddit / RSS-Feeds | `python3 common/trend/collect_public_feeds.de.py --days 1` |
| Trend | `common/trend/tavily_search.de.py` | Tavily-Websuche und -Extraktion | `python3 common/trend/tavily_search.de.py --mode search --query "..."` |
| Musik | `common/musica/master_audio.de.py` | Masst einen Track auf 24-Bit-WAV-PCM ab | `python3 common/musica/master_audio.de.py -i in.wav -o out.wav` |
| Musik | `common/musica/transcribe_audio.de.py` | Transkribiert Audio mit Zeitstempeln pro Wort | `python3 common/musica/transcribe_audio.de.py -i in.wav -o out.json` |
| Musik | `common/musica/render_lyric_video.de.py` | Erstellt ein Lyric-Video (16:9 / 9:16 / 1:1) | `python3 common/musica/render_lyric_video.de.py --audio a.wav --lyrics l.srt` |
| Steuern | `common/fisco/simulazione_royalty_2026.de.py` | Simuliert IRPEF + Aufschläge auf Zusatzeinkommen (ohne Umsatzsteuer-Identifikationsnummer) | `python3 common/fisco/simulazione_royalty_2026.de.py --lordi 1000 3000` |
| Steuern | `common/fisco/simulazione_piva_ordinaria_2026.de.py` | Vergleicht Netto mit / ohne gewöhnliche italienische Umsatzsteuer-Identifikationsnummer | `python3 common/fisco/simulazione_piva_ordinaria_2026.de.py --utili 3000 5000` |
| Grok | `optimization/grok/config/audit_grokbot.de.py` | Schreibgeschütztes Audit von Bots, Skills, Umgebungsvariablen, Git-Repo | `python3 optimization/grok/config/audit_grokbot.de.py --json` |
| OpenBot | `optimization/openbot/scripts/monitoraggio_token/monitoraggio_token.de.py` | Tägliche Überwachung der Token-Nutzung | `python3 .../monitoraggio_token.de.py` |
| OpenBot | `optimization/openbot/scripts/activepieces/activepieces.de.py` | Activepieces-Flow-Optimierung | `python3 .../activepieces.de.py` |
| OpenBot | `optimization/openbot/scripts/agno/agno-memory.de.py` | Mem0-Speicher + Prompt-Schema | `python3 .../agno-memory.de.py` |
| OpenBot | `optimization/openbot/scripts/hermes/skills-patterns.de.py` | Extrahiert wiederkehrende Prompt-Muster | `python3 .../skills-patterns.de.py` |
| OpenBot | `optimization/openbot/scripts/langgraph/chain-redesign.de.py` | Agenten-Ketten als DAG neu gestalten | `python3 .../chain-redesign.de.py` |
| OpenBot | `optimization/openbot/scripts/openclaw/openclaw.de.py` | Leitet Chat-Intents an Handler weiter | `python3 .../openclaw.de.py` |
| OpenBot | `optimization/openbot/scripts/pydantic-ai/schemas.de.py` | Typisierte Schemas für Prompts / Nutzung | `python3 .../schemas.de.py` |
| OpenBot | `optimization/openbot/scripts/smolagents/smolagents.de.py` | Prompt-Optimierung / -Kompaktierung | `python3 .../smolagents.de.py` |
| OpenBot | `optimization/openbot/scripts/triage_jira/triage_jira.de.py` | Schnelle Triage von MYP-Jira-Issues | `python3 .../triage_jira.de.py` |
| OpenBot | `optimization/openbot/scripts/modal-embed-memories.de.py` | Regeneriert Memory-Embeddings in Sidecar-JSON | `python3 .../modal-embed-memories.de.py` |
| OpenBot | `optimization/openbot/scripts/modal_embedding_integration.de.py` | Speichert / durchsucht Memory-Embeddings (Modal + Cosine) | `python3 .../modal_embedding_integration.de.py` |
| OpenBot | `optimization/openbot/skill/report-consumi-agenti/scripts/usage_report.de.py` | Agenten-Nutzungsbericht | `python3 .../usage_report.de.py` |
| Allgemein | `common/prompt_audit_periodic.de.py` | Periodische Prüfung der Größe von Prompts/AGENTS.md (Zeichen, geschätzte Token) | `python3 common/prompt_audit_periodic.de.py --help` |
| Gemeinsam | `common/cli_wrap.de.py` | CLI-Wrapper-Modul (Binär-Auflösung, Exit-Codes, Timeout) | von anderen Skripten importiert |
| Gemeinsam | `common/openbot_io.de.py` | Gemeinsames I/O-Modul (sichere CSV, atomares Schreiben) | von anderen Skripten importiert |

## 5. Skillkatalog — herunterladen, installieren, verwenden

148 wiederverwendbare OpenBot/Grok-Skills, jeweils in `optimization/openbot/skill/<slug>/` (oder `optimization/grok/skills/`). Jeder Skill-Ordner hat `SKILL.<lang>.md` (6 Sprachen) und eine Anleitung in `docs/skill-<slug>.md`. Die Skript-Dokumentation in `optimization/openbot/scripts/<slug>/` nutzt `README.<lang>.md` (keine Skills).

Einen Skill installieren:

```bash
cp -r optimization/openbot/skill/<slug>/ <target-workspace>/
# dann SKILL.<lang>.md lesen und den Schritten folgen
```

Vollständige Skill-Tabelle: `optimization/openbot/skill/README.md` (Name, Pfad, Funktion, Einsatzzweck).

## 6. So verwenden Sie ein Skript

```bash
python3 <script> --help          # shows options (where supported)
python3 <script> <args>          # run it
```

Skripte lesen Geheimnisse nur aus Umgebungsvariablen oder einer lokalen `.env` (niemals aus dem Repo). Exit-Codes: 0 OK, 1 Fehler, 2 ungültige Argumente, 124 Timeout.

## 7. So verwenden Sie einen Skill

1. Kopieren Sie den Skill-Ordner `optimization/openbot/skill/<slug>/` (oder `optimization/grok/skills/<slug>/`) in Ihren Agenten-Arbeitsbereich.
2. Lesen Sie `SKILL.<lang>.md` (Standard `en`) und befolgen Sie die Schritte in der angegebenen Reihenfolge.
3. Passen Sie Verweise an Ihren Kontext an (Benutzer, Dienste, Namen).
4. Optional fragen Sie einen Agenten: „Verwende den Skill `<slug>` für diese Aufgabe“.

## 8. Ausführliche Dokumentation (docs/)

Jedes Skript und jeder Skill hat eine detaillierte, für Menschen lesbare Datei in `docs/`:
- Skripte: `docs/<name>.md` — Zweck, Vorteile, Abhängigkeiten, Verwendung, wann zu verwenden, Beispiele, Exit-Codes.
- Skills: `docs/skill-<slug>.md` — Zweck, wann zu verwenden, wie zu verwenden, Beispiel.

Lesen Sie die Skill-Tabelle für Links: `optimization/openbot/skill/README.md`.

## Umgebungsvariablen (nur Namen; Werte in env oder `.env`, niemals im Repo)

`YT_CLIENT_SECRETS_FILE`, `YT_TOKEN_FILE`, `YT_API_KEY`, `IG_ACCESS_TOKEN`, `IG_BUSINESS_ACCOUNT_ID`, `IG_GRAPH_VERSION`, `IG_GRAPH_BASE`, `TIKTOK_ACCESS_TOKEN`, `TIKTOK_API_BASE`, `TIKTOK_PRIVACY_LEVEL`, `SOCIAL_QUEUE_FILE`, `YOUTUBE_API_KEY`, `GITHUB_TOKEN`, `GH_TOKEN`, `COLLECT_USER_AGENT`, `AGENT_DATA_DIR`, `AUDIT_*`, `OPENROUTER_API_KEY`, `GEMINI_API_KEY`, `GROQ_API_KEY`, `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`, `AI_GATEWAY_API_KEY`, `VERCEL_OIDC_TOKEN`, `OVH_AI_ENDPOINTS_ACCESS_TOKEN`, `TAVILY_API_KEY`, `CONTEXT7_API_KEY`, `DOCLING_BIN`, `OPENBOT_DB`, `RELIABILITY_DAYS`.

## Sicherheit

- Keine hardcodierten Token: nur Umgebungsvariablen oder `--env-file`.
- Token werden in Fehlern maskiert.
- `.env`, Token, Warteschlange und Sperrdateien sind von Git ausgeschlossen.
- Veröffentlichungen sind echt: `--dry-run` zum Ausprobieren verwenden.

## Dieses Projekt unterstützen

openbot-scripts ist kostenlos und Open Source. Wenn es Ihnen Zeit spart, hilft ein kleiner Kaffee, die Skripte und Skills zu pflegen: [ko-fi.com/imeriosp](https://ko-fi.com/imeriosp).

- Ko-fi passt für einmalige oder monatliche Spenden; die Alternative ist [PayPal.Me](https://www.paypal.me/ispagnuolo). Die **Sponsor**-Schaltfläche auf GitHub liest dieselben Links aus `.github/FUNDING.yml`.
- Spenden laufen über diese Plattformen nach deren Bedingungen: dieses Repository sieht und speichert keine Zahlungsdaten.
