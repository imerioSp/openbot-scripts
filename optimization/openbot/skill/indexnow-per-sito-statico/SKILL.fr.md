---
name: IndexNow pour site statique
description: Active IndexNow sur un site statique avec un fichier de clé public, un script qui n'envoie que les URL nouvelles ou modifiées et des étapes CI après le déploiement. Utilise-la quand tu dois notifier Bing ou d'autres moteurs à chaque publication.
example-prompt: Active IndexNow sur le site statique et vérifie que la clé est servie et que l'envoi fonctionne.
---

# IndexNow pour site statique

Résultat : le site sert `https://<host>/<clé>.txt` et, à chaque déploiement, notifie au moteur uniquement les URL nouvelles ou modifiées ; une deuxième exécution sans modifications n'envoie rien.

## 1. Identifie la racine statique et le déploiement

- Trouve le dossier qui se termine réellement dans le déploiement (ex. `public/` d'Astro/Vite, `dist/` de build) et le workflow qui publie.
- La clé doit être dans la racine servie : un fichier dans `src/` n'est pas publié.
- Règle : ne notifie pas les URL de preview ou noindex, car elles consomment du quota sans pouvoir être indexées.

## 2. Génère la clé et le fichier

- 32-128 caractères hexadécimaux : `openssl rand -hex 32`.
- Crée `<racine-statique>/<clé>.txt` contenant uniquement la clé.
- Règle : la clé est publique par définition ; ne la traite pas comme un secret et n'invente aucun token ou identifiant.

## 3. Écris le script d'envoi

Crée `scripts/indexnow.mjs` qui :

1. lit les URL depuis la sitemap du build (ou depuis la liste des pages publiées) ;
2. charge l'état sauvegardé (`.indexnow-state.json`, mappe URL -> hash ou timestamp) ;
3. compare et ne garde que les URL nouvelles ou avec contenu modifié ;
4. si la liste est vide, sort sans appeler l'API ;
5. sinon fait un POST vers `https://api.indexnow.org/indexnow` avec le header `Content-Type: application/json; charset=utf-8` et le body `{ host, key, keyLocation, urlList }` ;
6. sauvegarde l'état mis à jour uniquement après une réponse 200/202.

- `host` est le domaine sans schéma ni path ; `keyLocation` est l'URL absolue HTTPS du fichier de clé ; `urlList` contient des URL absolues.
- Règle : n'envoie pas toutes les URL à chaque fois, sinon la comparaison est inutile et le moteur ne reçoit que du bruit.
- Règle : ne sauvegarde pas l'état si l'API échoue, sinon les URL perdues ne seront plus jamais envoyées.

## 4. Ajoute l'étape CI après le déploiement

- Dans le job de production, après le déploiement : restaure l'état depuis le cache avec `key: indexnow-state-${{ github.run_id }}` et `restore-keys: indexnow-state-`, exécute le script, puis sauvegarde le cache avec la même key.
- Règle : une key unique par run plus un préfixe dans `restore-keys` est nécessaire car un cache déjà existant n'est pas écrasable.
- Règle : l'étape ne tourne qu'en production, jamais sur les preview.

## 5. Vérification

- `curl -s https://<host>/<clé>.txt` renvoie la clé et la réponse est 200.
- Exécute le script : l'API répond 200/202.
- Exécute à nouveau sans modifications : aucune requête ne doit partir.
- Règle : 200/202 confirme l'envoi, pas l'indexation ; le moteur peut quand même décider de ne pas indexer.