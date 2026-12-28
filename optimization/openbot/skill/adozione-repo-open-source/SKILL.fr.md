---
name: Adoption de dépôts open source
description: "Évalue, teste et adopte des dépôts open source pour les agents OpenBot :
  vérifie la licence et les prérequis, installe dans l'espace utilisateur, teste sur les
  cas réels, attribue un vote et une décision, puis coordonne le fork, l'adaptation,
  l'enregistrement MCP, la mise à jour des règles des agents et une seconde review
  finale."
---

# Adoption de dépôts open source

Utilise cette skill quand un ou plusieurs repos open source doivent être évalués pour les agents OpenBot et qu'il faut décider s'il faut les adopter, les tester ou les écarter.

## Règles de base
- Ne modifie pas les agents, profils ou configurations partagées sans OK explicite de l'utilisateur.
- Actions à risque (post, delete, dépenses, modifications irréversibles) uniquement avec approbation.
- Installations uniquement dans l'espace utilisateur : sur ce serveur il n'existe pas de sudo/root.
- Pas de données privées au-delà du nécessaire ; jamais de clés ni de secrets dans le chat ou dans les reports.

## Procédure

1. **Récolte les candidats et l'objectif.** Liste les repos proposés et, pour chacun, le cas d'usage réel des agents (qui l'utilise, quel processus il améliore). S'il manque le cas d'usage, demande-le avant de tester : tester sans besoin réel gaspille du travail.

2. **Inspecte le repo.** Lis le README et l'usage, la licence, le dernier commit et l'activité, les dépendances (Python/Node, modèles ML, API payantes), la présence de tests. Si la licence n'est pas déclarée, suspende et ne réutilise pas le code : sans licence tu n'as pas de droits de réutilisation.

3. **Évalue la licence et les implications d'usage.** Vérifie les permissions, les obligations (attribution, copyleft), l'usage commercial et la licence séparée des modèles, poids et données renvoyés : la licence du code ne couvre ni les données ni les poids du modèle. Pour le TTS/ML vérifie la licence du moteur et de la voix.

4. **Vérifie les prérequis et installe dans l'espace utilisateur.** Utilise des environnements dédiés (micromamba/uv/venv) et des wrappers dans `~/.local/bin`, sans toucher aux environnements partagés. Si les installations relèvent de l'agent Configuratore, transmets la demande précise (paquets, version, chemin). Confirme avec un import et la version.

5. **Teste sur les cas réels des agents, pas sur des démos.** Utilise des inputs réalistes et mesure la qualité, le temps, les erreurs et les cas limites ; garde les commandes et les outputs comme preuve. Répète sur au moins deux modalités ou inputs différents pour distinguer une limite de l'environnement d'un bug de l'outil, et compare avec l'outil actuellement en usage. Si un test ne démarre pas à cause d'une dépendance manquante, ne le déclare pas échoué : signale le blocage, demande l'installation et reprends quand l'environnement est prêt.

6. **Donne un vote 1-5 et une décision.** Choisis ADAPTER / TESTER / ÉCARTER avec une ligne de motif. Référence : 5 = prêt et meilleur que l'outil actuel ; 4 = utile, adaptable avec des règles d'usage ; 3 = prometteur mais non remplaçable ; 2 = médiocre ; 1 = inutile. Aucun vote sans le test qui le soutient.

7. **Répartis les tâches** pour les TESTER/ADAPTER aux agents compétents (qui teste, qui évalue dans les processus, qui inspecte la licence) et suis les réponses. Envoie un message complet par bot, sans chaînes ni répétitions.

8. **Fork si le repo reste.** Crée le fork dans un dossier partagé en conservant la licence, le copyright et la NOTICE originaux ; ne publie pas sur des repos ou registres publics sans OK. Retirer l'attribution viole la licence.

9. **Adapte les défauts et les outputs à nos agents.** Langue italienne, outputs compacts, descriptions des tools claires, gestion des résultats partiels, cache et backoff sur les rate limits. Ajoute un test pour chaque modification.

10. **Enregistre le serveur MCP uniquement avec OK explicite de l'utilisateur.** Préfère stdio s'il n'y a pas de service qui maintient un serveur HTTP vivant après un redémarrage. Après l'enregistrement, vérifie qu'il est ready et quels tools il expose. Signale qu'un serveur global doit être assigné aux agents individuels dans Marketplace > Apps : c'est une étape manuelle de l'utilisateur.

11. **Mets à jour les règles des agents concernés** avec l'usage correct (quand l'utiliser, commandes, limites, quoi vérifier), seulement après l'OK pour les configurations partagées. Ne touche pas aux agents non concernés.

12. **Seconde review complète.** Fais-la faire par CodeReviewBot sur la version finale, pas sur la première, et rapporte les résultats.

13. **Clôture avec un report consolidé.**

## À quoi doit ressembler le résultat
- Report en italien avec : table `repo | voto | decisione | motivo | verifica reale` ; ce qui a été testé et par qui ; ce qui fonctionne et ce qui non ; propositions d'adaptation avec coût estimé ; blocages et ce qui attend l'utilisateur.
- Bref et concret : commandes, outputs clés, temps. Aucun secret, aucune donnée personnelle.

## Comment vérifier
- Chaque ligne de la table a au moins un test ou une preuve attachée.
- Chaque ADAPTER a un fork avec licence maintenue, règles mises à jour et seconde review.
- Chaque TESTER indique le blocage et qui le débloque.
- Chaque ÉCARTER a une motivation (licence absente, qualité, inutilité).
- Aucune configuration partagée n'est modifiée sans OK déclaré.
