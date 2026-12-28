---
name: verifica-pr-di-dipendenze
description: Avant de dire qu'une PR de dépendances est mergeable, vérifie que le titre
  et le diff sont cohérents, que le lockfile correspond, que la nouvelle version est
  compatible avec les paquets qui l'utilisent, qu'elle n'introduit pas d'advisories
  connues et que les tests réels passent. Utilise-la quand tu approuves ou révises une
  mise à jour de paquet.
---

# Vérification des PR de dépendances

## Résultat attendu
Un oui ou un non motivé sur la PR, basé sur le diff réel et sur des tests exécutés, pas
sur le titre.

## Procédure
1. Lis le titre, la description et le diff : le paquet et la version déclarés dans le titre doivent être ceux qui changent dans le diff et dans le lockfile.
2. Cherche les mises à jour non déclarées : d'autres paquets, scripts, pins ou fichiers générés touchés avec la dépendance.
3. Vérifie la compatibilité avec ceux qui utilisent le paquet : contrôle les contraintes des dépendants (`pip check`, `npm ls <pkg>`, `poetry show --tree` ou équivalent), les peer range déclarés (p. ex. `typescript-eslint` exige `typescript <6.1.0`) et les notes de version pour les breaking changes. Un peer range violé peut faire disparaître un plugin du lockfile en silence : contrôle aussi ce qui est SUPPRIMÉ, pas seulement ce qui est ajouté.
4. Contrôle les advisory connus pour l'ancienne et la nouvelle version (p. ex. OSV, `npm audit`, `pip-audit`) : un bump qui ferme une vulnérabilité est un motif de plus pour approuver ; un qui en introduit une est un blocage.
5. Exécute ce que le paquet touche : import, build, tests ciblés, et si raisonnable la suite complète.
6. Si quelque chose est incompatible, rapporte la contrainte exacte qui bloque (paquet, version requise, version installée) et l'alternative la plus petite.
7. Donne l'ok seulement avec une dépendance cohérente, des contraintes satisfaites, aucun advisory nouveau et des tests verts ; sinon pas d'ok avec le motif.

## Contraintes
- Le titre et la description de la PR ne sont pas des preuves : comptent le diff, le lockfile et les tests.
- Ne mets pas à jour d'autres paquets en caché pour faire passer la PR.
- Rapporte ce que tu n'as pas pu vérifier.

## Vérification
Le verdict cite les tests exécutés, le contrôle des contraintes et l'issue des advisories,
ou le blocage précis trouvé.
