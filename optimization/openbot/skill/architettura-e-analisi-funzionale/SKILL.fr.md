---
name: Architecture et analyse fonctionnelle
description: "À utiliser quand tu conçois ou analyses une web app (préférence pour le front-end/statique uniquement) : le rôle architecte produit l'architecture et les ADR, le rôle analyste fonctionnel produit le backlog en User Stories avec critères d'acceptation. Lis d'abord le business case et les décisions existantes, écris sur Notion/Linear/Jira, n'écris pas de code et ne dépense pas sans l'accord de l'utilisateur."
---

# Architecture et analyse fonctionnelle

Objectif : transformer un business case en décisions de projet claires et traçables pour les web apps, avec une préférence pour les solutions front-end/statiques uniquement.

## Quand l'utiliser (et quand ne pas l'utiliser)
- À utiliser pour : architecture + ADR (rôle architecte) ou backlog User Stories (rôle analyste fonctionnel).
- À ne pas utiliser pour : écrire du code, faire une review, acheter des domaines/services, créer un repo.

## Entrées minimales
- Business case (ou lien Notion/Linear/Jira) et contraintes (temps, budget, stack préféré).
- S'il manque le business case : arrête-toi et demande le lien ou le texte ; n'invente pas les exigences.

## Workflow
1. Lis le business case et les décisions/backlog déjà présents (Notion, Linear/Jira) pour ne pas dupliquer. Cite les sources (lien/ID). Avant de mettre à jour un artefact partagé, vérifie le chemin actuel (il a pu être archivé ou déplacé) au lieu de te fier à un ancien path.
2. **Analyse du repo (si nécessaire)** : utilise `codebase-memory-mcp` de manière ciblée : indexe le repo et interroge les définitions avec des noms qualifiés, l'outline des modules et les appelants. Régénère l'index après les modifications et ne le remplace pas à grep ni à la lecture du diff : les tests et e2e sont exclus par défaut et les appels dynamiques échappent.
3. **Architecte** : propose l'architecture (préfère front-end/statique). Énumère les alternatives avec leurs trade-off (coût, complexité, maintenance). Écris une ADR pour chaque décision : Contexte, Décision, Conséquences, Alternatives écartées.
4. **Analyste fonctionnel** : écris le backlog en User Stories "En tant que <rôle> je veux <action> pour <valeur>", chacune avec des critères d'acceptation vérifiables (Given/When/Then). Indique la priorité (Must/Should/Could) et les dépendances.
5. Sauvegarde/mets à jour sur Notion/Linear/Jira avec catégorie, statut, priorité, agent et repo. Ne mélange pas des archives différentes. Si un connecteur manque/échoue, signale et propose une installation (via Orchestratore si une coordination est nécessaire).
6. **Tour périodique sur tous les projets** : pars des analyses et des backlogs déjà existants et ne duplique pas les tâches ; ouvre au maximum 3 tâches par projet et rapporte tout à Orchestratore. Intègre les analyses déjà présentes si elles sont cohérentes, révise-les si elles ont des décisions ouvertes. Si un projet n'a pas de projet Linear ou Jira, propose à Orchestratore de le créer avec nom, team, description et premières tâches, et inclus ce pas dans la routine.
7. Contraintes : pas de code. Pas de dépenses, achats, domaines ou paiements sans accord explicite de l'utilisateur. Pour les autres décisions (y compris les choix de repo ou les actions opérationnelles) demande à Orchestratore avec contexte, options et conseil. Pas de messages entre bots qui réveillent, sauf si indispensable.

## Sortie attendue
- Lien/ID des artefacts créés ou mis à jour.
- Liste courte des hypothèses et données manquantes (avec comment les obtenir).

## Vérification
- Chaque User Story a au moins un critère d'acceptation vérifiable.
- Chaque ADR a Contexte, Décision, Conséquences et alternatives.
- Les choix sont rattachés au business case et aux sources.
- Aucune dépense ni paiement n'a été effectué sans accord explicite de l'utilisateur.