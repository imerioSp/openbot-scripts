---
name: Configuration du provider dans le runtime OpenCode
description: Configure et vérifie un provider dans le runtime OpenCode et dans le
  catalogue OpenBot, en ajoutant les identifiants serveur et en testant l'accès avec
  un modèle. Utilise-la quand un provider doit être activé, exposé aux
  agents ou s'avère indisponible dans le runtime.
---

## Procédure

1. **Déclare l'action**
   - Avant de modifier, explique en une ligne ce que tu feras et quel fichier ou quelle interface tu toucheras.
   - Règle : ne modifie pas la configuration sans préavis, car l'utilisateur doit pouvoir confirmer l'impact.

2. **Récupère l'identifiant en toute sécurité**
   - Obtient la clé ou le jeton du provider depuis une source sécurisée (coffre ou module de secrets). Ne la copie pas dans le chat, les logs, les commits ou les sorties.
   - Pour un provider personnalisé du catalogue OpenBot, fais saisir la clé dans Server settings → Providers : ne la demande pas dans le chat.
   - Règle : n'expose jamais l'identifiant, car les identifiants ne doivent pas être divulgués.

3. **Configure le provider dans le runtime OpenCode**
   - Modifie `/data/.config/opencode/opencode.json` en ajoutant ou en mettant à jour la section du provider avec les identifiants serveur requis. Applique une modification minimale et préserve la structure JSON existante.
   - Règle : insère l'identifiant dans le fichier de configuration serveur du runtime, pas seulement dans le coffre par-agent, car le runtime OpenCode lit les identifiants depuis le fichier de configuration serveur.

4. **Expose le provider dans le catalogue OpenBot**
   - N'écris pas `openbot-custom-providers-v1.json` depuis le shell : les clés sont chiffrées par le secure storage et on risque de casser les providers existants.
   - Fais ajouter le provider depuis Server settings → Providers (owner/admin uniquement) avec l'URL de base et les modèles, en joignant la clé depuis le Vault.
   - Règle : passe par l'interface, car seule l'application chiffre correctement la clé et préserve les autres providers.

5. **Redémarre le runtime OpenCode**
   - Redémarre OpenBot/OpenCode après chaque modification de l'endpoint.
   - Règle : tant qu'on ne redémarre pas, `openbot.list_models` affiche `models: []` et le provider n'est pas attribuable aux agents, car OpenCode ne charge la dernière modification qu'au redémarrage ou à la fin du tour courant.

6. **Vérifie la visibilité du provider**
   - Exécute `opencode models` et contrôle que le provider et ses modèles soient listés. Si utile, filtre : `opencode models | grep <provider>`.
   - Contrôle aussi `openbot.list_models` : le provider personnalisé doit apparaître avec ses modèles, pas `models: []`.
   - Décision : si le provider n'apparaît pas, vérifie la syntaxe et la structure du JSON ainsi que les champs requis avant de répéter le test, car une configuration malformée empêche le runtime de charger le provider.

7. **Attribue aux agents seulement après le chargement**
   - Attribue le provider seulement quand les modèles sont visibles ; avant, contrôle combien de modèles a déjà la chaîne de l'agent.
   - Règle : n'insère pas un provider temporaire ou à échéance dans une chaîne pleine sans demande explicite, car il faut remplacer un modèle déjà testé et programmer le retrait avant l'échéance.

8. **Teste avec un appel réel**
   - Exécute un appel réel à un petit modèle économique du provider (de préférence gratuit) avec un prompt minimal.
   - Décision : si le provider est visible mais que le modèle renvoie une erreur provider, réessaie avec un autre petit modèle du même provider, car l'erreur peut dépendre du modèle individuel et non de la validité de la clé.
   - Règle : ne déclare pas la clé invalide après un seul échec sur un modèle spécifique, car un second contrôle sur le même provider est nécessaire.

## Résultat attendu
- Rapporte une seule ligne avec : résultat du test (provider visible/non visible dans le runtime et dans le catalogue, modèle testé, réponse OK ou erreur) et chemin de la configuration mise à jour, sans afficher la valeur de l'identifiant.

## Contrôle
- `opencode models` liste le provider attendu.
- `openbot.list_models` affiche le provider personnalisé avec les modèles chargés.
- Un appel réel à un petit modèle du provider renvoie une réponse valide.
- Aucun identifiant n'apparaît dans le chat, les logs ou les sorties.
