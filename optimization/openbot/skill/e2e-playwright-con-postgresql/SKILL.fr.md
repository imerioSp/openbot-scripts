---
name: E2E Playwright avec PostgreSQL
description: Exécute les tests end-to-end Playwright sur une app qui nécessite
  PostgreSQL et une session admin, en utilisant le cluster partagé pgtest et une
  base de données dédiée avec uniquement des données fictives. À utiliser quand
  les E2E échouent ou ne démarrent pas faute de base de données ou de login
  admin, ou quand on vérifie une PR qui touche des flux authentifiés.
---

# Procédure

## 1. Prépare l'environnement
- Vérifie les commandes du projet (package.json, Makefile, CI) et utilise celles prévues pour unit, lint, typecheck et build.
- Lis `/data/tools/pgtest/README.md` avant de toucher au cluster.
- Utilise une preview locale (`astro preview`, `next dev/start` sur build local, `vercel preview`) ou un déploiement Vercel de type preview.
- Règle : n'ouvre jamais de domaines de production ; si une preview manque, signale-le et saute le test navigateur.

## 2. Démarre le cluster partagé
- `pgtest status`.
- S'il est éteint : `pgtest start`.
- Note l'état initial : il sert au nettoyage final.
- Connexion : `postgresql://postgres:<password>@127.0.0.1:5433/<db>`.
- Règle : ne réutilise pas la base de données d'autres agents, car les tests se contaminent entre eux ; crée une base de données dédiée.

## 3. Crée la base de données dédiée
- `createdb -h 127.0.0.1 -p 5433 -U postgres <progetto>_te_<contesto>`
- Peuple-la avec des seed ou fixtures uniquement avec des données fictives.
- Règle : pas de données de production, personnelles ni d'identifiants réels, car la base est partagée et temporaire.

## 4. Configure la session admin
- Génère un hash bcrypt pour le mot de passe admin de test et place-le dans le seed ou la base.
- Vérifie la connexion de l'app à la base avant d'explorer le login.
- Règle : si le login admin échoue, vérifie d'abord la base correcte et le hash bcrypt valide, car la session n'est pas en cause quand ceux-ci sont bons ; ne contourne pas l'authentification de l'app.

## 5. Lance l'app en local
- Pointe l'app vers la base dédiée via une variable d'environnement (ex. `DATABASE_URL`).
- Attends que le port ou le healthcheck réponde avant de lancer Playwright.
- Règle : ne change pas la logique de production, sauf le minimum nécessaire pour rendre le code testable.

## 6. Exécute les E2E
- Smoke : `npx playwright test <spec-smoke> --project=chromium`.
- Spec ciblé : `npx playwright test <spec> --project=chromium`.
- Pour exclure les flaky : `npx playwright test <spec> --repeat-each=3`.
- Sauve les logs dans un dossier temporaire (`--reporter=list` ou sortie sur fichier).
- Pour les flux 401 vérifie : dialogue de re-login, brouillon et sélection conservés, re-login réel.
- Règle : utilise Chromium comme en CI, car d'autres moteurs peuvent ne pas être installés dans le job.
- Pour les tests iPhone avec WebKit utilise le wrapper qui configure Xvfb et laisse `headless: false`, car sans display le navigateur ne démarre pas.

## 7. Nettoyage
- Arrête l'app.
- `dropdb -h 127.0.0.1 -p 5433 -U postgres <progetto>_te_<contesto>`
- `pgtest stop` seulement si le cluster était éteint avant le run ; sinon laisse-le allumé.
- Règle : n'arrête pas un cluster déjà actif, car tu interromps le travail d'autres agents.

# Résultat
- Rapport par ticket ou projet : PASS/FAIL, commande exécutée, nombre de tests, preuve essentielle et logs.
- Si un test est rouge, rapporte la commande en échec et la sortie essentielle, sans passer au suivant en silence.
- Ne fais ni merge, ni déploiement, ni PR, ni issue sans ok explicite.
- S'il n'y a rien à signaler, utilise `routine_no_update`.

# Vérification
- Le spec ciblé passe 3 fois sur 3 sans flaky.
- La base dédiée est supprimée et le cluster est dans son état initial.
- Le rapport cite les liens vers les logs ou la PR et le compte des tests verts.
