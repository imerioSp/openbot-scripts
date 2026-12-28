---
name: report-consumi-agenti
description: "Utilise-la quand l'utilisateur ou l'Orchestrateur demandent combien de tokens et crédits les agents ont consommé (aujourd'hui, hier, par bot ou par modèle), une comparaison entre jours ou la fiabilité d'un modèle. Lit la base de données locale d'OpenBot avec un script Python et rend un tableau synthétique avec un indice de fiabilité par modèle."
---

# Rapport de consommations des agents

Objectif : donner des chiffres réels sur les consommations, sans les inventer et sans ouvrir le navigateur.

## Source des données
- DB locale : Linux `/data/.config/OpenBot/openbot.db` (ou `~/.config/OpenBot/openbot.db`) ; Windows `%APPDATA%\OpenBot\openbot.db`. Table `agent_usage_records` (lecture seule). Override : variable `OPENBOT_DB`.
- Colonnes : `agent_id`, `provider`, `model`, `occurred_at` (UTC), `tokens_json`, `estimated_cost_usd`, `rate_basis`.
- `tokens_json` clés : `uncachedInput`, `cachedInput`, `cacheCreation`, `output` (total = somme des quatre).
- Fiabilité : aussi `projection_turns` (état des tours) et `agent_usage_activity` (modèle par tour).
- Aucun tool OpenBot n'expose ces nombres : utilise toujours ces tables.

## Étapes
1. Exécute `python3 scripts/usage_report.fr.py` (sur Windows : `py`). Affiche les totaux d'aujourd'hui et d'hier (fuseau Europe/Rome), par bot et par modèle, et à la fin la fiabilité des modèles.
2. Période différente : passe les dates `YYYY-MM-DD YYYY-MM-DD`.
3. Convertis `agent_id` en noms lisibles avec `openbot.list_agents`.
4. Signale toujours : les tokens incluent l'input en cache ; les coûts sont à 0 quand les modèles sont gratuits.

## Fiabilité des modèles (indice IA)
Mesurée sur les 30 derniers jours (variable `RELIABILITY_DAYS` pour changer la fenêtre), par modèle :

- **Appels vides** : registre de consommation avec 0 tokens, c'est-à-dire des appels sans réponse utile. Taux = vides / appels.
- **Tours échoués** : tours avec état `failed` attribués au modèle actif à la dernière activité du tour. Taux = échoués / tours. Les tours `interrupted` (arrêtés par la personne) ne comptent pas.
- **Abandons** : tours où le modèle a été remplacé par un autre modèle (fallback). Taux = abandons / tours.

Formule : `IA = 100 - %appels vides - %tours échoués - 0.5 x %abandons`, bornée à 0-100.

- **HAUTE** : IA >= 90, **MOYENNE** : 70-89, **BASSE** : < 70.
- Sous 10 échantillons (appels + tours), le modèle est "données insuffisantes" : aucun jugement.
- Un tour avec plusieurs modèles compte pour chacun ; l'échoué va seulement au dernier.
- C'est un proxy : un tour échoué peut aussi dépendre d'erreurs d'outils ou du contexte, pas seulement du modèle. Avec peu d'échantillons l'indice est bruité.

## Contraintes
- Aucune écriture sur la base de données (SELECT uniquement).
- Un seul message à l'utilisateur, tableau court (max 10 lignes), en italien.
- Ne relis pas le chat ni le transcript : les nombres sortent de la base de données.
- Si le DB ou le script manque, rapporte-le avec le chemin attendu et arrête-toi (n'invente pas de nombres).
