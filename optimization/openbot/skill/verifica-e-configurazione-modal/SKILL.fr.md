---
name: Vérification et configuration de Modal
description: "Vérifie et configure Modal quand le CLI n'est pas compatible :
  contrôle la key dans le vault, utilise l'interface web pour les endpoints et les
  tests, et valide inference et batch processing."
---

# Vérification et configuration de Modal

## Quand utiliser
Utilise cette procédure quand le déploiement CLI de Modal rencontre des problèmes de
compatibilité (p. ex. Python 3.12, entrypoints FastAPI), ou quand il faut tester des
modèles en inference et en batch processing sans s'appuyer sur le CLI.

## Procédure

1. **Vérifie la Modal key dans le vault**
   - Contrôle que la clé Modal soit présente dans le vault du profil utilisateur.
   - Si elle manque, demande-la à l'utilisateur ou fais-lui effectuer le sign-in sur modal.com.
   - N'expose jamais la clé dans le chat.

2. **Vérifie l'état du compte Modal**
   - Accède à la dashboard web de Modal avec la clé vérifiée.
   - Confirme qu'il n'y ait pas d'app ou d'endpoint déjà déployés en conflit.

3. **Choisis CLI ou interface web**
   - Si le CLI `modal` fonctionne sans erreurs d'entrypoint ou de version Python, utilise
     `modal deploy` ou `modal serve`.
   - Si le CLI signale des erreurs de compatibilité (p. ex. « no entrypoints », Python 3.12,
     FastAPI), passe à l'interface web de Modal (modal.com) pour créer les endpoints et
     tester les modèles.

4. **Crée l'endpoint ou la fonction via l'interface web**
   - Dans la dashboard de Modal, crée l'endpoint pour l'inférence du modèle, le batch job ou
     l'embedding partagé.
   - Configure le runtime et les dépendances nécessaires.

5. **Teste le flux de bout en bout**
   - Invoque l'endpoint créé et vérifie qu'il réponde correctement.
   - Si le flux inclut OpenBot, vérifie que le payload arrive et que la signature (HMAC ou
     « Use the sender's secret ») soit configurée.

6. **Documente les résultats et évalue coûts/bénéfices**
   - Compare la consommation et les coûts de Modal aux providers free-tier actuels.
   - Décide d'appliquer Modal à de nouveaux flux ou de se limiter au webhook déjà
     fonctionnel.

## Règles
- Vérifie toujours la Modal key dans le vault avant de continuer → évite les échecs
  d'authentification et l'exposition accidentelle de secrets.
- N'utilise pas le CLI s'il signale des erreurs d'entrypoint ou de version Python → le
  déploiement échouerait et exigerait des contournements complexes.
- Préfère l'interface web quand le CLI n'est pas compatible → permet de tester inference et
  batch même sans déploiement CLI.
- N'expose jamais de token ou de clé dans le chat → protège les identifiants du compte.
- Compare les coûts et l'intégration aux providers free-tier avant d'étendre l'usage de
  Modal → évite des dépenses inutiles sans bénéfices mesurables.

## Résultat attendu et vérification
- La Modal key est vérifiée et active sur le bon profil.
- L'endpoint ou la fonction Modal est créé (via CLI si compatible, sinon via web interface).
- Un appel de test à l'endpoint renvoie une réponse 200 et le payload arrive à destination.
- Les coûts estimés sont comparés aux providers free-tier et documentés.
