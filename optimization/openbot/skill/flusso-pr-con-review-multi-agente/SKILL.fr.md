---
name: Flux de PR avec revue multi-agents
description: "Gère une PR de l'ouverture au merge avec une revue multi-agents :
  ouvre la PR, prévient Orchestratore qui active CodeReviewBot, Test Engineer et
  Security Reviewer, et seulement à checks verts fait intervenir DevOpsBot pour
  le merge. Utilise-la pour chaque PR."
---

# Flux de PR avec revue multi-agents

## Procédure

1. **Partis du ticket.** Quand tu reçois une issue ou un bug, procède au fix sans demander de confirmation ; demande seulement s'il manque des informations essentielles. Si plusieurs tickets décrivent le même problème, vérifie qu'ils sont des doublons et couvre-les avec un seul patch en les citant tous.

2. **Applique la correction minimale sur un branch dédié.** Clôt le ticket sans toucher de code non lié : un diff large ralentit la revue et le merge.

3. **Vérifie en local avant d'ouvrir la PR.** Exécute le lint, la test suite du projet et le build ; ajoute des tests du comportement correct quand le fix l'exige. N'ouvre pas la PR avec des checks locaux rouges : la pipeline multi-agents repartirait des mêmes erreurs.

4. **Ouvre la PR.** Décris : tickets couverts avec liens, fichiers modifiés, symptôme et cause, fix, commandes et vérifications effectuées, ce qui reste hors scope. Ne fais ni merge, ni deploy, ni dépenses à cette étape.

5. **Prévient Orchestratore juste après l'ouverture.** Ne te contente pas d'attendre la révision de l'utilisateur : Orchestratore active CodeReviewBot (revue du code), Test Engineer (test suite du projet) et Security Reviewer (revue de sécurité). Sans cet avis, la PR reste bloquée.

6. **Gère les issues des checks.** Pour chaque remarque : corrige dans la même PR si elle est dans le périmètre ; si elle est hors scope ou non bloquante, trace-la dans un ticket séparé et déclare-la dans la PR. Mets à jour la PR avec les références aux tickets, en citant ceux déjà existants au lieu d'en ouvrir de nouveaux pour les doublons.

7. **Clôt le flux seulement quand tous les checks sont verts.** Quand la revue du code, la test suite et la sécurité sont ok, Orchestratore fait intervenir DevOpsBot pour le merge. Le merge n'a lieu qu'après l'ok explicite de l'utilisateur : ne merge pas toi-même, même si la PR est verte.

8. **Rapporte l'issue.** Énumère la PR avec le lien, les fichiers modifiés, les vérifications effectuées, les checks terminés et ce qui reste ouvert.

## Pièges

- Après la PR, prévient Orchestratore, pas seulement l'utilisateur : sans avis, la revue, les tests et la sécurité ne démarrent pas (étape 5).
- Ne merge pas et ne déploie pas à checks verts : le merge passe par DevOpsBot et le deploy exige un ok explicite (étapes 4 et 7).
- Une security review sans vulnérabilité ne clôt pas les remarques non sécurité : trie-les en tickets et décide s'ils sont dans le scope (étape 6).
- N'ouvre pas de nouvelles issues pour des problèmes déjà tracés : réfère-toi aux tickets existants, même quand ils sont des doublons (étapes 1 et 6).
- Les notes non bloquantes (ex. CSS) restent hors de la PR : déclare-les et trace-les, n'élargis pas le diff (étapes 2 et 6).

## À quoi le résultat doit ressembler

- Synthèse brève en français, en ouverture, avec l'action demandée à l'utilisateur (généralement révision et merge).
- Lien vers la PR et les tickets, liste des fichiers modifiés, résultat chiffré du lint, des tests et du build.
- Aucun deploy ni dépense déclarée s'ils ne sont pas demandés ; ton direct.

## Comment contrôler

- PR ouverte et mise à jour avec toutes les références aux tickets.
- Orchestratore prévenu et les trois checks (code, tests, sécurité) effectués.
- Lint sans erreurs, tests verts, build ok.
- Merge seulement après l'ok de l'utilisateur ; tickets mis à jour ou clôturés.
