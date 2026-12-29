---
name: Déploiement Cloudflare Pages (upload direct)
description: Publie un site statique sur Cloudflare Pages par upload direct (wrangler), depuis un terminal ou via GitHub Actions après un push. À utiliser quand le projet Pages n'est pas relié à Git ou qu'il faut un déploiement manuel/automatique du dossier statique, avec vérification et rollback.
---

# Déploiement Cloudflare Pages (upload direct)

## Quand l'utiliser
- Le projet Cloudflare Pages n'est pas connecté au dépôt (ou le lien ne fonctionne pas) et vous voulez publier le dossier statique.
- Vous voulez un déploiement automatique post-push sur `main` via GitHub Actions.
- Vous voulez un déploiement manuel reproductible depuis un terminal.

## Entrées
- Dossier à publier (ex. `website/`).
- Nom du projet Pages et compte Cloudflare.
- Jeton Cloudflare avec permission Pages:Edit (jamais dans le dépôt : variable d'environnement ou fichier Vault).

## Procédure
1. **Pré-vol** : vérifier que le dossier existe et contient le site prêt ; contrôler branche/commit (`git status`, `git log -1`). Ne pas inclure de secrets dans le dossier publié.
2. **Secrets** : exporter `CLOUDFLARE_API_TOKEN` et `CLOUDFLARE_ACCOUNT_ID` (ou `CLOUDFLARE_API_TOKEN_FILE`). Ne jamais committer de jetons ni les écrire dans des fichiers.
3. **Déploiement manuel** (à la racine du dépôt) :
   - `CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... PAGES_DIRECTORY=website CLOUDFLARE_PAGES_PROJECT=<nom> ./scripts/deploy-cloudflare-pages.sh`
   - Essai sans publier : `DRY_RUN=true ... ./scripts/deploy-cloudflare-pages.sh`.
4. **Déploiement automatique post-push** (GitHub Actions) : workflow `.github/workflows/deploy-cloudflare-pages.yml` sur push vers `main`.
   - Définir les secrets du dépôt `CLOUDFLARE_API_TOKEN` et `CLOUDFLARE_ACCOUNT_ID` (Settings > Secrets and variables > Actions).
   - Le workflow exécute le script et publie `website/`.
5. **Vérification** : ouvrir l'URL Pages (`https://<projet>.pages.dev/`) et vérifier statut 200, contenu clé, console navigateur et ressources.
6. **Rollback** : Cloudflare Dashboard > Workers & Pages > projet > Deployments > déploiement précédent > Rollback to this deployment. Puis revérifier l'URL.

## Résultat
- Une ligne : `projet | environnement | commit | URL | résultat | rollback`.
- Si non déployé : blocage exact (secret manquant, permission, erreur wrangler) et prochaine étape.

## Règles
- Aucun secret dans le dépôt, les logs ou les arguments partagés.
- Aucune dépense : utiliser le plan/les ressources existants.
- Ne pas commit/push sauf demande explicite.
