---
name: GitHub PR merge fallback
description: "Effectue la fusion d'une pull request quand l'intégration GitHub renvoie 403, en utilisant les API REST avec un token récupéré depuis la Vault. Utilise-la quand la fusion automatique échoue à cause des permissions de l'intégration sur une PR avec un CI vert."
---

# GitHub PR merge fallback

## Quand l'utiliser
- Fusion automatique échouée avec `403 Resource not accessible by integration` sur une PR avec un CI vert.
- Ne pas l'utiliser pour forcer une PR non fusionnable ou avec un CI rouge.

## Procédure
1. **Vérifie la CI** (GitHub Actions/Vercel ou autres checks). Poursuis uniquement si tous les checks requis sont verts et que la PR est fusionnable.
   - CI rouge/en cours ou conflits : arrête-toi et signale (la fusion via API ne contourne pas les contrôles).
2. **Tente la fusion normale** via l'intégration GitHub.
   - `403 Resource not accessible by integration` → passe au fallback.
   - `405` non fusionnable → vérifie les conflits/l'état des checks, ne réessaie pas au hasard.
3. **Token depuis la Vault** (secret manager), jamais depuis le chat. Assigne-le à une variable d'environnement (`$TOKEN`) et ne l'affiche jamais (ni en output, ni en log, ni dans le message final).
4. **Fusion via REST** (méthode `merge` par défaut ; utilise `squash` ou `rebase` uniquement si la repo ou l'utilisateur le demande) :
   ```bash
   curl -s -X PUT "https://api.github.com/repos/{owner}/{repo}/pulls/{n}/merge" \
     -H "Authorization: token $TOKEN" \
     -H "Accept: application/vnd.github+json" \
     -d '{"merge_method":"merge"}'
   ```
   - Si un tool MCP n'est pas dans le catalogue, charge-le d'abord avec `tool_search` et utilise le nom qualifié exact.
5. **Confirmation** : lis la réponse JSON (`merged: true` et `sha`). Si `merged: false`, lis le message et corrige la cause avant de réessayer (une fois).
6. **Traçabilité** : passe l'issue/task lié à Done ; crée une issue résiduelle si nécessaire.
7. **Rapport** : un seul message à l'utilisateur (italien) avec la PR fusionnée, le SHA, le CI vert, ce qui reste.

## Vérification
- `merged: true` et SHA présent dans la réponse API.
- PR fermée et fusionnée sur GitHub.
- CI vert sur la branche de destination après la fusion.
- Issue liée passée à Done.
- Aucun secret dans le chat/les logs.