# openbot-scripts

Scripts CLI réutilisables et compétences OpenBot / Grok. Installables par langue — **par défaut : anglais**.

## 1. Récupérer le dépôt

```bash
git clone https://github.com/imerioSp/openbot-scripts.git
cd openbot-scripts
```

## 2. Installation

```bash
# Linux/macOS
python3 -m venv .venv && source .venv/bin/activate
python3 -m pip install -e .            # base: requests
python3 -m pip install -e ".[all]"     # tous les extras (optionnel)
```

```powershell
# Windows
py -m venv .venv; .venv\Scripts\Activate.ps1
py -m pip install -e ".[all]"
```

Nécessite Python 3.10+. Vous pouvez aussi exécuter les scripts sans les installer : `python3 <script> --help` (il suffit de `pip install requests`).

## 3. Choisir une langue (par défaut : anglais)

Les fichiers sont publiés par langue avec un suffixe. Langue par défaut = anglais (`en`).

| Élément | Canonique / par défaut | Autres langues |
|---|---|---|
| Scripts Python | `nome.py` (italien, rétrocompatible) | `nome.en.py`, `nome.fr.py`, `nome.es.py`, `nome.de.py`, `nome.pt.py` |
| Compétences | `SKILL.it.md` | `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md` |
| README / docs | `README.md` (par défaut EN) | `README.en.md`, `README.it.md`, `README.fr.md`, `README.es.md`, `README.de.md`, `README.pt.md` |

Pour utiliser une langue, copiez uniquement les fichiers avec ce suffixe (plus les modules partagés `common/openbot_io.py`, `common/cli_wrap.py` si un script en a besoin):

```bash
# Exemple : utiliser les fichiers de skill en français
cp optimization/openbot/skill/<slug>/SKILL.fr.md <target>/
```

```bash
# Exemple : utiliser les fichiers de script en anglais
cp common/llm/free_llm.en.py <target>/
```

Convention complète : `i18n/README.md`. Les scripts conservent un comportement et des paramètres CLI identiques dans chaque langue ; seuls les textes destinés aux utilisateurs changent. La logique, les clés JSON, les noms de variables d'environnement, les noms d'outils/agents/variables et les chemins ne sont jamais traduits.

## 4. Catalogue de scripts — télécharger, installer, utiliser

Chaque ligne : script, ce qu'il fait, commande d'installation/utilisation rapide. Détails complets (avantages, fonctionnement, cas d'usage, codes de sortie) dans `docs/<name>.md`.

| Domaine | Script | Ce qu'il fait | Utilisation rapide |
|---|---|---|---|
| LLM | `common/llm/free_llm.py` | Appeler un LLM gratuit (OpenRouter, Gemini, Groq, Cloudflare, Vercel, OVH) depuis la CLI | `python3 common/llm/free_llm.py --provider openrouter --prompt "..."` |
| LLM | `common/llm/headroom_compress.py` | Compresser les logs / le JSON / le texte pour réduire les jetons | `python3 common/llm/headroom_compress.py file.log --stats` |
| Docs | `common/docs/trafilatura_extract.py` | Extraire le texte principal d'une URL / d'un fichier HTML / de stdin | `python3 common/docs/trafilatura_extract.py --url https://example.com` |
| Docs | `common/docs/normattiva_md.py` | Convertir les lois italiennes (XML Akoma Ntoso / normattiva.it) en Markdown | `python3 common/docs/normattiva_md.py --input legge.xml --output legge.md` |
| Docs | `common/docs/markitdown_convert.py` | Convertir PDF / DOCX / XLSX / HTML / CSV en Markdown | `python3 common/docs/markitdown_convert.py doc.pdf --output doc.md` |
| Docs | `common/docs/docling_convert.py` | Convertir des PDF avec des tableaux complexes en Markdown ou JSON | `python3 common/docs/docling_convert.py tabella.pdf --format json` |
| Docs | `common/docs/context7_docs.py` | Télécharger la documentation à jour d'une bibliothèque publique depuis Context7 | `python3 common/docs/context7_docs.py --library zod --topic schema` |
| Data | `common/data/duckdb_query.py` | Exécuter du SQL DuckDB sur des fichiers CSV / JSON / Parquet | `python3 common/data/duckdb_query.py --input d.csv --query "SELECT * FROM input"` |
| SEO | `common/seo/seo_audit.py` | Audit technique SEO + GEO d'un site | `python3 common/seo/seo_audit.py https://example.com` |
| SEO | `common/seo/siteone_crawler.py` | Explorer et analyser un site | `python3 common/seo/siteone_crawler.py https://example.com` |
| SEO | `common/seo/lighthouse_audit.py` | Audit Lighthouse d'une page | `python3 common/seo/lighthouse_audit.py https://example.com` |
| QA | `common/qa/axe_audit.py` | Audit d'accessibilité WCAG avec axe-core | `python3 common/qa/axe_audit.py https://example.com` |
| Social | `common/social_api.py` | Publier / gérer YouTube, Instagram, TikTok | `python3 common/social_api.py youtube status VIDEO_ID` |
| Trend | `common/trend/youtube_trends.py` | Rechercher des vidéos YouTube et des suggestions | `python3 common/trend/youtube_trends.py suggest "query"` |
| Trend | `common/trend/google_trends.py` | Comparer l'intérêt de recherche entre mots-clés | `python3 common/trend/google_trends.py ...` |
| Trend | `common/trend/collect_public_feeds.py` | Collecter les flux Hacker News / GitHub / Reddit / RSS | `python3 common/trend/collect_public_feeds.py --days 1` |
| Trend | `common/trend/tavily_search.py` | Recherche web et extraction avec Tavily | `python3 common/trend/tavily_search.py --mode search --query "..."` |
| Musique | `common/musica/master_audio.py` | Masteriser un titre en WAV PCM 24-bit | `python3 common/musica/master_audio.py -i in.wav -o out.wav` |
| Musique | `common/musica/transcribe_audio.py` | Transcrire l'audio avec des horodatages par mot | `python3 common/musica/transcribe_audio.py -i in.wav -o out.json` |
| Musique | `common/musica/render_lyric_video.py` | Créer une vidéo de paroles (16:9 / 9:16 / 1:1) | `python3 common/musica/render_lyric_video.py --audio a.wav --lyrics l.srt` |
| Fiscalité | `common/fisco/simulazione_royalty_2026.py` | Simuler l'IRPEF + les surtaxes sur les revenus supplémentaires (sans numéro de TVA) | `python3 common/fisco/simulazione_royalty_2026.py --lordi 1000 3000` |
| Fiscalité | `common/fisco/simulazione_piva_ordinaria_2026.py` | Comparer le net avec / sans numéro de TVA ordinaire italien | `python3 common/fisco/simulazione_piva_ordinaria_2026.py --utili 3000 5000` |
| Grok | `optimization/grok/config/audit_grokbot.py` | Audit en lecture seule des bots, compétences, env, dépôt git | `python3 optimization/grok/config/audit_grokbot.py --json` |
| OpenBot | `optimization/openbot/scripts/monitoraggio_token/monitoraggio_token.py` | Surveillance quotidienne de l'utilisation des jetons | `python3 .../monitoraggio_token.py` |
| OpenBot | `optimization/openbot/scripts/activepieces/activepieces.py` | Optimisation des flux Activepieces | `python3 .../activepieces.py` |
| OpenBot | `optimization/openbot/scripts/agno/agno-memory.py` | Mémoire Mem0 + schéma de prompt | `python3 .../agno-memory.py` |
| OpenBot | `optimization/openbot/scripts/hermes/skills-patterns.py` | Extraire les modèles de prompts récurrents | `python3 .../skills-patterns.py` |
| OpenBot | `optimization/openbot/scripts/langgraph/chain-redesign.py` | Redessiner les chaînes d'agents en DAG | `python3 .../chain-redesign.py` |
| OpenBot | `optimization/openbot/scripts/openclaw/openclaw.py` | Router les intentions de chat vers les gestionnaires | `python3 .../openclaw.py` |
| OpenBot | `optimization/openbot/scripts/pydantic-ai/schemas.py` | Schémas typés pour les prompts / l'utilisation | `python3 .../schemas.py` |
| OpenBot | `optimization/openbot/scripts/smolagents/smolagents.py` | Optimisation / compaction de prompts | `python3 .../smolagents.py` |
| OpenBot | `optimization/openbot/scripts/triage_jira/triage_jira.py` | Tri rapide des problèmes Jira MYP | `python3 .../triage_jira.py` |
| OpenBot | `optimization/openbot/scripts/modal-embed-memories.py` | Régénérer les embeddings de mémoire vers un JSON sidecar | `python3 .../modal-embed-memories.py` |
| OpenBot | `optimization/openbot/scripts/modal_embedding_integration.py` | Enregistrer / rechercher des embeddings de mémoire (Modal + cosine) | `python3 .../modal_embedding_integration.py` |
| OpenBot | `optimization/openbot/skill/report-consumi-agenti/scripts/usage_report.py` | Rapport d'utilisation des agents | `python3 .../usage_report.py` |
| Commun | `common/prompt_audit_periodic.py` | Audit périodique de la taille des prompts/AGENTS.md (caractères, jetons estimés) | `python3 common/prompt_audit_periodic.py --help` |
| Shared | `common/cli_wrap.py` | Module wrapper CLI (résolution binaire, codes de sortie, délai d'attente) | importé par les autres scripts |
| Shared | `common/openbot_io.py` | Module d'E/S partagé (CSV sûr, écriture atomique) | importé par les autres scripts |

## 5. Catalogue de compétences — télécharger, installer, utiliser

148 compétences OpenBot / Grok réutilisables, chacune dans `optimization/openbot/skill/<slug>/` (ou `optimization/grok/skills/`). Chaque dossier de compétence contient `SKILL.<lang>.md` (6 langues) et un guide dans `docs/skill-<slug>.md`. La documentation des scripts dans `optimization/openbot/scripts/<slug>/` utilise `README.<lang>.md` (ce ne sont pas des compétences).

Installer une compétence :

```bash
cp -r optimization/openbot/skill/<slug>/ <target-workspace>/
# puis lire SKILL.<lang>.md et suivre les étapes
```

Table complète des compétences : `optimization/openbot/skill/README.md` (nom, chemin, ce qu'elle fait, quand l'utiliser).

## 6. Comment utiliser un script

```bash
python3 <script> --help          # shows options (where supported)
python3 <script> <args>          # run it
```

Les scripts lisent les secrets uniquement depuis les variables d'environnement ou un fichier `.env` local (jamais depuis le dépôt). Codes de sortie : 0 ok, 1 erreur, 2 arguments invalides, 124 délai d'attente.

## 7. Comment utiliser une compétence

1. Copiez le dossier de compétence `optimization/openbot/skill/<slug>/` (ou `optimization/grok/skills/<slug>/`) dans votre espace de travail agent.
2. Lisez `SKILL.<lang>.md` (par défaut `en`) et suivez les étapes dans l'ordre.
3. Adaptez les références à votre contexte (utilisateurs, services, noms).
4. Optionnellement, demandez à un agent : « utilisez la compétence `<slug>` pour cette tâche ».

## 8. Documentation détaillée (docs/)

Chaque script et compétence dispose d'un fichier détaillé lisible par un humain dans `docs/` :
- scripts : `docs/<name>.md` — objectif, avantages, dépendances, utilisation, cas d'usage, exemples, codes de sortie.
- compétences : `docs/skill-<slug>.md` — objectif, cas d'usage, utilisation, exemple.

Lisez le tableau des compétences pour les liens : `optimization/openbot/skill/README.md`.

## Variables d'environnement (noms uniquement ; valeurs dans env ou `.env`, jamais dans le dépôt)

`YT_CLIENT_SECRETS_FILE`, `YT_TOKEN_FILE`, `YT_API_KEY`, `IG_ACCESS_TOKEN`, `IG_BUSINESS_ACCOUNT_ID`, `IG_GRAPH_VERSION`, `IG_GRAPH_BASE`, `TIKTOK_ACCESS_TOKEN`, `TIKTOK_API_BASE`, `TIKTOK_PRIVACY_LEVEL`, `SOCIAL_QUEUE_FILE`, `YOUTUBE_API_KEY`, `GITHUB_TOKEN`, `GH_TOKEN`, `COLLECT_USER_AGENT`, `AGENT_DATA_DIR`, `AUDIT_*`, `OPENROUTER_API_KEY`, `GEMINI_API_KEY`, `GROQ_API_KEY`, `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`, `AI_GATEWAY_API_KEY`, `VERCEL_OIDC_TOKEN`, `OVH_AI_ENDPOINTS_ACCESS_TOKEN`, `TAVILY_API_KEY`, `CONTEXT7_API_KEY`, `DOCLING_BIN`, `OPENBOT_DB`, `RELIABILITY_DAYS`.

## Sécurité

- Pas de tokens en dur : variables d'environnement ou `--env-file` uniquement.
- Les tokens sont masqués dans les erreurs.
- `.env`, tokens, fichiers de file d'attente et de verrouillage sont exclus de git.
- Les publications sont réelles : utilisez `--dry-run` pour essayer.
