---
name: OpenRouter en tant que fallback
description: Configurez les modèles gratuits OpenRouter comme fallback dans OpenCode via un proxy local qui réécrit /v1 en /api/v1 et un provider personnalisé dans l'interface, sans modifier le runtime ni dépenser rien.
---

# OpenRouter en tant que fallback

## Procédure

1. Vérifiez l'accès direct à l'API OpenRouter en utilisant la clé déjà présente dans le Vault (`OPENROUTER_API_KEY`), sans l'afficher. Testez chaque modèle candidat `:free` avec un appel réel et conservez uniquement ceux qui répondent correctement.
   - Règle : n'incluez jamais de modèles non testés ou ceux avec 429, timeout, erreur 400 ou réponse vide.

2. Démarrez un proxy local persistant sur `127.0.0.1:8788`.
   - Doit transférer vers `https://openrouter.ai`.
   - Doit réécrire le préfixe de chemin `/v1` en `/api/v1`.
   - Doit conserver l'en-tête `Authorization` et les autres en-têtes de la demande.
   - Règle : ne pas modifier le binaire ou le runtime OpenCode ; le proxy est la seule correction du chemin.

3. Vérifiez le proxy avant de toucher la configuration.
   - Contrôlez que le processus soit actif.
   - Effectuez un appel de test vers le proxy et confirmez le HTTP 200.
   - Règle : si le proxy ne répond pas, arrêtez-vous et restaurez l'état précédent ; n'ajoutez pas de providers non fonctionnants.

4. Ajoutez OpenRouter en tant que provider personnalisé depuis l'interface OpenCode, sans modifier manuellement le `opencode.json`.
   - Chemin UI : Paramètres du serveur > Providers > Provider personnalisé > Ajouter.
   - Nom : `openrouter-proxy`.
   - Type : OpenAI-compatible.
   - Base URL : `http://127.0.0.1:8788/v1`.
   - Clé API : sélectionnez `OPENROUTER_API_KEY` dans le Vault ; n'écrivez pas la valeur en clair.
   - Modèles : uniquement les modèles `:free` déjà testés et fonctionnels.
   - Règle : une entrée écrite à la main dans le fichier n'est pas lue sans redémarrage et sans secret chiffré ; utilisez toujours l'interface.

5. Présentez les éléments au format copiable : nom du provider, type, URL de base, référence à la clé dans le Vault et liste exacte des modèles.
   - Règle : n'exposez jamais la valeur de la clé.

6. Vérifiez que le provider apparaît dans le catalogue (`list_models`).
   - S'il n'apparaît pas, le runtime charge les providers au démarrage et ne met pas à jour dynamiquement.
   - Règle : ne redémarrez pas le processus principal sans OK explicite de l'utilisateur, car cela interrompt les agents en production.

7. Testez chaque modèle via le runtime, pas seulement via curl ou le proxy.
   - Utilisez le format `openrouter-proxy/<modèle>`.
   - Acceptez uniquement les modèles qui renvoient une réponse valide.
   - Règle : excluez les modèles avec rate limit, timeout ou erreur 400, même s'ils fonctionnent via l'API directe.

8. Mise à jour des chaînes d'agents uniquement après vérification runtime.
   - Ajoutez les modèles fonctionnants comme fallbacks.
   - Conservez les chaînes opérationnelles existantes jusqu'à ce que le nouveau provider soit confirmé dans le catalogue.
   - Règle : pas de frais ; n'utilisez que des modèles `:free`.

9. Maintenez le proxy en fonctionnement.
   - Vérifiez périodiquement que le processus tourne et renvoie HTTP 200.
   - Règle : si le proxy s'arrête, les modèles `openrouter-proxy` deviennent inutilisables ; ne supprimez pas les fallbacks existants avant de confirmer la restauration.