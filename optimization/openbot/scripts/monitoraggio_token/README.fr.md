name: monitoraggio-consumi-token-giornaliero
description: "Script pour le suivi quotidien de la consommation de tokens : exécute la routine de synthèse à 21:00 Europe/Rome, enregistre l'output sur Mem0 avec budget tracking, output court pour Telegram. Réutilise les données déjà en mémoire (budget 50K add/mois, ~23% utilisé)."
version: 1

## Procédure

1. **Exécute la routine** à 21:00 Europe/Rome (ou manuellement : `openbot.run_routine monitoraggio-consumi-token-giornaliero`).
2. **Interroge openbot.db** (table agent_usage_records) pour la veille 00:00-24:00.
3. **Calcule les totaux** : input, output, costo_usd, costo_eur par bot et par modèle.
4. **Enregistre sur Mem0** avec `add_memory({text: "Riassunto token GiornoX: totale N token, M bot, costo $0.00 EUR 0.00", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.
5. **Output court** : afficher uniquement 2-3 lignes essentielles (total de tokens, coût, éventuels dépassements).
6. **Ne pas inventer de données** : si openbot.db est vide, signaler « Nessun dato disponibile per oggi ».

## Contraintes
- Horaire fixe : 21:00 Europe/Rome (après le run de 00:25, les données de la veille sont écrites).
- Budget mensuel Mem0 : 50K add/mois ~23% utilisé (ne pas dépasser).
- Output : maximum 3 lignes, aucun tableau complexe.
- Clés/secret jamais dans le chat : utiliser Vault ou variables d'environnement (.env).
- Idempotence : si déjà exécuté aujourd'hui, ne pas répéter (vérifier la date du run précédent).

## Vérification
- Exécution manuelle : `python monitoraggio_token.fr.py` doit afficher 2-3 lignes essentielles.
- Exécution planifiée : la routine à 21:00 Europe/Rome exécute les étapes 2-5 automatiquement.
- Output attendu : `Totale token: ~XXX (input+output). Costo: $0.00 EUR 0.00. Giorno: YYYY-MM-DD.`