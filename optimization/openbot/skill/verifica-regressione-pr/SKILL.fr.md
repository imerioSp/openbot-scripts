---
name: Vérification de régression PR
description: "Vérifie en local une PR avant le merge : checkout du SHA, installation des
  dépendances, lint/test/build du projet, contrôle de la couverture de la feature touchée
  et rapport Status/Result/Evidence. Utilise-la quand on te demande de vérifier une PR ou
  une régression sur un branch."
example-prompt: Vérifie la régression de la PR #123 sur le nouveau SHA et dis-moi si elle est verte.
---

# Vérification de régression PR

## Procédure

1. **Récolte les données de la PR.** Note le repo, le numéro de PR, le branch, le SHA head, les fichiers touchés et le but. S'il manque le SHA, lis-le depuis la PR (GitHub/API) et travaille sur celui-là, pas sur un commit plus vieux.
2. **Prépare un checkout propre.** Clone ou mets à jour le repo dans `/tmp/opencode/<repo>` (ou un dossier temporaire dédié). Fais le checkout du branch/SHA de la PR. Ne travaille pas sur des copies sales utilisées pour autre chose.
3. **Installe et déduis les commandes.** Lis `package.json`, `Makefile`, la CI ou le README pour les commandes réelles de lint, test et build. Utilise les commandes du projet (p. ex. `npm ci`, `npm run lint`, `npx vitest run`, `npm run build`), pas des commandes inventées.
4. **Contrôle la couverture de la feature.** Compare les fichiers touchés par la PR aux tests existants. Si la feature/le fix n'est pas couvert, ajoute ou mets à jour uniquement des tests (aucune logique de production). Si la couverture est adaptée, exécute les tests existants.
5. **Exécute les vérifications.** Lance lint, test et build (et le typecheck s'il est prévu). Rapporte le compte exact (p. ex. 227/227, 34 fichiers) et l'issue de lint/build. Si une commande échoue, rapporte la commande, l'erreur essentielle, et si l'échec vient du code ou de l'environnement.
6. **Contrôles spécifiques du fix.** Vérifie explicitement le cas signalé (p. ex. double événement, révocation du consentement, état 401, cas limite du bug). Un vert générique ne suffit pas si le cas de la PR n'a pas été exercé.
7. **Nettoyage et limites.** Pas de merge, pas de deploy, pas de modification de production. Tu ne peux push que des fichiers de test nouveaux ou modifiés, et seulement après avoir vérifié que le diff ne contient que des tests. Si le push n'est pas nécessaire, laisse le checkout dans /tmp.

## Résultat

Réponds avec :
- **Status :** vert/rouge/bloqué.
- **Result :** ce qui a été vérifié (lint/test/build, couverture du cas PR).
- **Evidence :** repo/PR/SHA, commandes, comptes, fichiers de test touchés.

Sans logs bavards, sans merge/deploy, sans ouvrir d'issue sauf demande explicite.

## Vérification

- Le SHA vérifié coïncide avec le head de la PR.
- Les commandes rapportées sont celles réellement exécutées.
- Le compte des tests est explicite et le cas du bug est couvert ou motivatement non couvert.
- Aucun fichier de production modifié/pushé.
