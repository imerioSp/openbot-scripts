---
name: "Script Python partagés"
description: "Utilise-la avant d'exécuter une activité répétitive ou quand tu crées un script Python : cherche d'abord les script existants (free_llm.fr.py, duckdb_query.fr.py, docling_convert.fr.py, context7_docs.fr.py, markitdown_convert.fr.py, tavily_search.fr.py, transcribe_audio.fr.py), rends les nouveaux script génériques et versionne-les dans le repository des script partagés."
---
# Quand utiliser un script Python

Utilise un script Python au lieu de répéter des pas manuels pour les activités répétitives : contrôles périodiques, calculs, analyses SQL sur CSV/JSON/Parquet, conversions PDF/documents, mastering audio, transcriptions, génération vidéo, rapports, appels à des modèles free, recherches/extractions web et lectures ou synchronisations depuis des API.

## Passages

1. **Cherche d'abord si un script existe déjà.**
   - Vérifie le repository partagé des script (clone local ou lecture distante) et vérifie s'il couvre déjà le travail ou s'il suffit d'ajouter un paramètre.
   - **Modèles LLM gratuits (`llm/free_llm.fr.py`) :**
     - `--provider openrouter` (env `OPENROUTER_API_KEY`) : part d'un modèle free et applique un **fallback automatique sur 429/5xx et sur les réponses vides** vers les autres modèles free de la chaîne, jusqu'à `openrouter/free`.
     - `--provider ovh` : tier anonyme UE, sans API key, utile comme fallback d'urgence pour des textes courts publics.
     - `--provider groq` (env `GROQ_API_KEY`).
     - `--provider cloudflare` (env `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID`) : Cloudflare Workers AI.
     - `--provider vercel` (env `AI_GATEWAY_API_KEY` ou `VERCEL_OIDC_TOKEN`) : Vercel AI Gateway.
     - `--provider gemini` (env `GEMINI_API_KEY`).
     - **Confidentialité :** utilise les free tier externes **seulement sur des données non privées et non sensibles** (jamais de données fiscales ou personnelles).
   - **Recherches web et documentation de libraries :**
     - Pour les recherches/extractions web, utilise un connecteur de recherche, ou `trend/tavily_search.fr.py`, `trend/collect_public_feeds.fr.py`, `docs/trafilatura_extract.fr.py`.
     - Pour la documentation à jour de libraries/frameworks publics, utilise un connecteur de documentation ou `docs/context7_docs.fr.py` (fonctionne sans clé sur l'API publique).
   - **Documents et PDF :**
     - Utilise `docs/markitdown_convert.fr.py` pour HTML, DOCX, XLSX et PDF simples.
     - Utilise `docs/docling_convert.fr.py` quand le PDF contient des **tableaux complexes** à extraire fidèlement en Markdown ou JSON.
   - **Analyses de données sur CSV/JSON/Parquet :**
     - Utilise `data/duckdb_query.fr.py` (`--input`, `--query` ou `--sql-file`, `--format table|json|csv`) pour des agrégations SQL rapides.
   - **Transcription audio :** utilise `musica/transcribe_audio.fr.py` ; avec `--backend groq` (env `GROQ_API_KEY`) la transcription est bien plus rapide que le CPU local.
   - Si un script utile existe déjà, réutilise-le ou étends-le au lieu d'en écrire un doublon.

2. **Conçois le script de manière réutilisable.**
   - Accepte les inputs, chemins et options depuis la ligne de commande (`argparse`) et supporte `--dry-run` quand il exécute des actions externes ou des modifications.
   - N'insère pas de chemins fixes d'un seul projet, ni de noms de fichiers rigides, ni de clés API ou identifiants dans le code : lis les secrets uniquement depuis les variables d'environnement.
   - Place le script dans le dossier thématique le plus adapté du repository (par exemple `llm/`, `data/`, `docs/`, `musica/`, `trend/`, `fisco/`, `seo/`, `qa/`).

3. **Vérifie avant de versionner.**
   - Exécute `python3 -m py_compile` et un test unitaire ou smoke test dans `tests/`.
   - Vérifie avec `git diff` qu'il n'y a pas de tokens, mots de passe, fichiers temporaires, données personnelles/fiscales ou output lourd.

4. **Versionne pour un usage futur.**
   - Mets à jour le `README.md` avec une ligne claire (ce que fait le script et commande d'exemple).
   - Fais le commit avec un message clair. Le push et tout changement de visibilité restent soumis aux règles d'approbation du propriétaire.
   - Ne fais pas de push de secrets, de gros fichiers binaires ou de données personnelles/fiscales.
