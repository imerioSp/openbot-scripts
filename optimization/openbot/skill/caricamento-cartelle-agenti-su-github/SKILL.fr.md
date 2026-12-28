---
name: Téléversement de dossiers d'agents sur GitHub
description: "Téléverse les dossiers de scripts des agents sur GitHub de manière sûre :
  vérifie les secrets et le tracking git avant commit et push."
---

# Téléversement de dossiers d'agents sur GitHub

## Procédure

1. **Inspecte chaque dossier et fichier à ajouter** (`find <repo>/... -type f | head -100; echo ---; ls -la <repo>`) : cherche les secrets réels (`.env*`, `client_secret*.json`, `*secrets*.json`, `*token*.json`, `*embeddings*.json`, clés OAuth, ID de compte) et les données personnelles, même dans les sidecar JSON de grande taille.
   - Règle : vérifie d'abord chaque dossier et fichier pour les secrets réels — un secret committé reste dans l'historique du repo même après suppression.
2. **Vérifie que les règles d'ignore couvrent tous les fichiers sensibles** : mets à jour `.gitignore` en local (ex. `client_secret*.json`, `*embeddings*.json`, ajoutés à `.env*`, `*secrets*.json`, `*token*.json`) sans jamais committer les fichiers sensibles.
3. **Contrôle ce qui est déjà en tracking** (`git ls-files`, `git status`) : des fichiers avec secrets ont pu être tracés par des commits précédents et les règles d'ignore ne les excluent pas rétroactivement.
   - Règle : vérifie toujours ce qui est en tracking avant de committer et de pusher — un fichier déjà tracé échappe aux règles d'ignore.
4. **Retire du tracking les fichiers sensibles** (`git rm --cached <file>`) avant de committer et de pusher, en les gardant seulement en local et **sans les supprimer du disque**.
   - Règle : `--cached` retire seulement de l'index ; sans lui, tu supprimerais des données qui doivent rester locales.
5. **Ajoute les dossiers sûrs** (seulement `SKILL.md` + scripts `.py`, aucun secret hardcodé dans les scripts) : `git add <dossiers>`, commit par groupe logique (ignore, dossiers, suppressions), push sur la branche indiquée.
   - Règle : commits séparés pour les changements de sécurité, les ajouts et les suppressions — rend l'historique vérifiable.
6. **Ne commit pas sans demande explicite de l'utilisateur** sur les repos partagés : prépare les changements locaux, explique quels dossiers sont génériques/sûrs, et attends le oui.
   - Règle : sur les repos partagés, le commit exige une autorisation explicite — évite les push non convenus.

## Résultat et vérification

- Commits pushés contenant seulement les dossiers d'agents sûrs, avec un `.gitignore` couvrant les patterns sensibles et les fichiers secrets retirés du tracking.
- Vérification finale : `git ls-files | grep -E 'env|secret|token|embed'` ne montre aucun fichier sensible en tracking ; les fichiers sensibles existent encore en local (`ls` les trouve) et ne sont pas supprimés du disque ; aucun secret hardcodé dans les scripts ajoutés.