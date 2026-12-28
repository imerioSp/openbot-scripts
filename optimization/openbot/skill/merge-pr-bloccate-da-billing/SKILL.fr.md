---
name: Fusion de PR bloquées par la facturation
description: "Gère les PR bloquées uniquement par la limite de dépenses ou par des paiements en échec sur GitHub Actions : les sépare des échecs réels, demande l'ok de l'utilisateur et fait exécuter l'admin merge par DevOpsBot, en résolvant les éventuels conflits suivants. Utilise-la quand les check rouges de plusieurs PR dépendent de la facturation d'Actions."
---

# Fusion de PR bloquées par la facturation

## Procédure

1. **Vérifie l'identité GitHub** avec `get_me` avant toute écriture. Utilise le connecteur GitHub de Composio ; passe au connecteur MCP seulement si Composio ne fonctionne pas. N'écris pas si l'identité n'est pas celle attendue.

2. **Liste les PR indiquées** et pour chacune lis `mergeable_state`, les check requis, les annotations des job et les review. Si la branche est en retard sur `main`, mets-la à jour seulement quand les nouveaux check peuvent réellement démarrer.

3. **Classifie chaque check rouge** :
   - c'est un blocage de facturation si les annotations des job parlent de paiements en échec ou de spending limit, et que les job n'exécutent aucune étape réelle ;
   - c'est un échec réel s'il y a un test rouge ou en timeout, une erreur de build, de lint, de types ou de dépendances.
   Si tu trouves un échec réel, excluts cette PR du merge et attribue le fix à l'agent responsable en indiquant la PR, le check et les fichiers/lignes disponibles.

4. **N'attribue pas de fix de code pour la seule facturation.** Rassemble les PR bloquées uniquement par la facturation, explique à l'utilisateur qu'il faut débloquer Billing & plans de GitHub et demande l'ok explicite pour l'admin merge. Sans ok explicite, ne procède pas.

5. **Avec l'ok de l'utilisateur, charge DevOpsBot** de faire l'admin merge des seules PR indiquées comme bloquées par la facturation. Précise que l'autorisation couvre les check rouges dus à la facturation, qu'il ne doit pas faire de force push et qu'il doit restaurer les protections de la branche après les merge. Note opérationnelle : `gh pr merge --admin` seul ne contourne pas les check obligatoires si `enforce_admins` est actif ; la procédure qui fonctionne consiste à lire la protection, sauver la valeur ORIGINALE de `enforce_admins`, la désactiver, faire le merge via l'API REST (`merge_method: merge`), puis remettre la valeur d'origine et la vérifier.

6. **Contrôle les résultats.** Si un merge génère des conflits, résous-les en gardant la version la plus complète du document ou le superset des données ; vérifie la cohérence des compteurs, des clés uniques, des formats et des URL ; fais un push non-force et répète le merge.

7. **Rapporte pour chaque PR** : numéro, résultat (mergée, bloquée, en attente), SHA de merge si mergée, motif du blocage si bloquée. Si rien n'a changé, n'envoie pas de message.

## Règles et pièges

- Vérifie toujours l'identité avant une écriture : tu évites des merge attribués au mauvais utilisateur.
- Ne traite pas la facturation comme un bug de code : tu attribuerais du travail inutile aux agents de développement.
- Exclue toujours les PR avec des échecs réels : un admin merge ne doit pas masquer des tests ou des build cassés.
- Ne fais pas d'admin merge sans ok explicite de l'utilisateur : c'est une action qui contourne les check.
- Ne fais pas de force push et ne modifie pas de code hors des conflits : le périmètre reste merge et résolution des conflits.
- Avant de désactiver `enforce_admins`, sauve la valeur d'origine : certains repo l'ont déjà désactivée, et la réactiver « par sécurité » changerait la configuration. Après le merge, restaure la valeur d'origine et vérifie-la.
- Dans la résolution des conflits, ne choisis pas une partie à l'aveugle : compare contenu, complétude et données, et conserve le superset.

## Format du résultat

Réponds en italien, court et sec, avec un tableau ou une liste par PR. Inclue toujours le numéro de PR, le résultat, le SHA de merge et le motif du blocage. Ajoute une ligne finale seulement pour ce qui requiert encore une action de l'utilisateur.

## Vérification finale

Avant de clore, vérifie que : chaque PR indiquée soit mergée avec SHA ou bloquée avec motif ; aucune PR avec échec réel n'ait été mergée ; aucun force push n'ait été fait ; aucune modification n'ait eu lieu hors des fichiers en conflit ; les protections de la branche soient revenues à l'état d'origine (même valeur de `enforce_admins` qu'avant).