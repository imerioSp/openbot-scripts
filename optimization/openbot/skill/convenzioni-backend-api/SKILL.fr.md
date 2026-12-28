---
name: conventions-backend-api
description: Conventions pour le développement backend (API, DB, erreurs, sécurité,
  migrations). Utilise-les quand tu écris ou modifies des endpoints backend, des modèles
  de données ou des jobs.
---

# Conventions backend/API

## Objectif
Code backend prévisible, sécurisé et facile à modifier.

## Procédure
1. **Contrat** : entrée validée (schéma), sortie typée, erreurs cohérentes (code/message).
2. **Données** : migrations réversibles, requêtes sûres (paramétrées), transactions quand nécessaire.
3. **Sécurité** : authn/authz sur chaque endpoint sensible, pas de secrets dans le code/les logs, rate limiting quand nécessaire.
   - Pour les allowlists d'URL externes, ne compte pas uniquement sur `urlparse` : rejette les backslashes, le userinfo et les ports non standard, compare le netloc canonique et normalise l'URL avant l'utilisation, car requests/urllib3 peut se connecter à un hôte différent de celui que `urlparse` rapporte.
   - Pour les secrets des webhooks, refuse par défaut s'ils manquent ; n'autorise l'opt-out qu'en développement local explicite, jamais en production ni sur les previews Vercel.
4. **Fiabilité** : idempotence pour les opérations répétables, timeouts/retries sensés, logs utiles.
5. **Tests** : happy path + cas limites/erreurs.

## Sortie
- Notes sur le contrat, les migrations, les risques, les tests ajoutés.

## Vérification
- Validation des entrées présente.
- Pas de secrets codés en dur ; les erreurs n'exposent pas de détails internes.
- Allowlist d'URL couverte par des tests avec hôte externe, redirections et URLs avec userinfo ou backslashes.
- Webhook sans secret rejeté même hors production.
