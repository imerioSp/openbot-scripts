---
name: coordination-du-travail-seo
description: "Coordonne un travail SEO de l'analyse à la livraison : vérifie
  les exigences et le code, prépare les spécifications d'implémentation et les passe
  immédiatement au réalisateur ; gère les décisions via l'Orchestrateur. Utilise-le quand
  une intervention SEO requiert une analyse, un handoff ou un choix opérationnel."
---

## Procédure

1. **Récolte le contexte et le périmètre**
   - Lis la demande, les spécifications disponibles et le code ou les fichiers pertinents (templates, sitemap, robots, canonical, meta, données structurées, feeds, contenus).
   - Délimite le domaine : stratégie/spécifications/vérification SEO relèvent de ton rôle ; écriture de code, publication et dépenses non.
   - Règle : si une source n'est pas accessible, utilise les spécifications locales et le code comme preuve et déclare ce qui a été vérifié, pour que les conclusions restent traçables.

2. **Vérifie l'état actuel par rapport aux exigences**
   - Mappe chaque critère SEO à une preuve concrète (fichier, route, sortie générée, comportement observé) et classe : fait, écart, hors périmètre.
   - Contrôle l'indexabilité, le canonical, meta/title/H1, sitemap/feed, les données structurées et l'état des pages (actives/archivées) uniquement avec les vérifications autorisées.
   - Règle : n'invente pas de données, métriques, avis ou notes ; omets ou signale les données réelles manquantes, car des valeurs fabriquées nuisent au SEO et à la confiance.

3. **Prépare des spécifications d'implémentation précises**
   - Pour chaque écart indique : fichier/section à toucher, modification requise, critère d'acceptation, impact SEO et contrôles à effectuer (contrôle types/build, tests automatisés pertinents, smoke test sur les routes principales, inspection de la sortie générée).
   - Garde les spécifications cohérentes avec la structure, le naming et les patterns existants ; sépare clairement ce qui va à FrontendBot/BackendBot de ce qui reste ta vérification.
   - Règle : livre des spécifications actionnables et pas du code d'implémentation, car l'implémentation revient à l'agent désigné.

4. **Livre immédiatement au réalisateur**
   - Dès que les spécifications sont prêtes, délégue immédiatement à l'agent implémenteur approprié (FrontendBot ou BackendBot) avec contexte, fichiers, critères, contraintes (pas de publication, pas de dépense, pas de données inventées) et tests requis.
   - N'inclus que les agents autorisés pour un nouvel engagement : OptimizerBot, Dr. Eggbot ou Orchestrateur ; pour l'implémentation utilise le bot compétent.
   - Règle : n'attends pas de confirmation avant la livraison, car attendre inutilement bloque l'exécution.

5. **Gère les décisions pendant le travail**
   - Quand une décision est nécessaire (priorité, compromis, ambiguïté d'exigence, blocage), implique l'Orchestrateur avec un contexte synthétique, des options, risque/bénéfice et une proposition claire.
   - Après la réponse, applique le choix de l'Orchestrateur et mets à jour les spécifications ou la coordination en conséquence.
   - Règle : ne décide pas unilatéralement sur des points ambigus, car l'alignement opérationnel doit rester explicite.

6. **Clôture avec un rapport vérifiable**
   - Rapporte : zones/fichiers impliqués, résultat, écarts ouverts, tests/vérifications effectués, blocages et prochaine étape.
   - Distingue ce qui est vérifié de ce qui ne l'est pas (p. ex. non vérifié en production/live).

## Résultat attendu
- Spécifications SEO complètes, cohérentes avec le code et les critères requis, livrées sans attente au réalisateur.
- Éventuelles décisions tracées via l'Orchestrateur, avec le choix final appliqué.
- Rapport final court, opérationnel et sans ambiguïté sur l'état et les responsabilités.

## Vérification
- Chaque exigence a un statut explicite (fait/écart/hors périmètre) avec preuve.
- Les spécifications indiquent fichier, critère d'acceptation et contrôles.
- Le handoff a eu lieu immédiatement après la préparation des spécifications.
- Chaque décision non banale contient contexte, proposition et choix de l'Orchestrateur.
- Le rapport distingue vérifié/non vérifié et n'inclut pas d'actions non autorisées (déploiement, dépense, données inventées).
