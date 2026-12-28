---
name: Connekteurs Google via Composio
description: "Génère des liens d'autorisation Composio (connect.composio.dev/link/...) pour connecter Gmail, Google Drive et YouTube sans utiliser le navigateur, avec une expiration courte et une vérification de l'activation ; gère plusieurs comptes distincts par adresse."
---

# Connekteurs Google via Composio

## Procédure
1. Pour chaque service demandé (Gmail, Google Drive, YouTube) et pour chaque compte, génère un lien Composio `connect.composio.dev/link/...` via l'outil de connexion Composio.
   - Ne tente pas de compléter l'autorisation via le navigateur : la page Google doit être ouverte uniquement par l'utilisateur.
2. Envoie tous les liens dans un seul message, listés par service et par compte. Indique l'expiration (dans les 10 minutes) : un lien expiré doit être regénéré, pas réutilisé.
3. Demande à l'utilisateur d'autoriser chaque lien avec le compte Google correct et de répondre « fait » après chaque autorisation.
4. Après chaque confirmation, vérifie immédiatement avec l'outil Composio que le connecteur est actif. Confirme quels comptes sont actifs avant de déclarer terminé.
5. Pour chaque compte au-delà du premier, génère de nouveaux liens dédiés.
   - N'assigne pas d'alias : le connecteur ne les accepte pas ; les comptes se distinguent par adresse.
   - Ne réutilise pas les liens de comptes déjà connectés (chaque autorisation vaut pour un seul compte).
   - Demande confirmation du compte actif après l'autorisation.
6. Après chaque vérification, nettoie avec l'outil Composio les connexions restées en attente (les liens non utilisés restent pending et brouillent l'état).
7. À la fin, l'utilisation se fait directement via le connecteur, sans ouvrir le navigateur.

## Contraintes
- Aucun secret dans le chat.
- Ne déclare pas « connecté » sans vérification Composio.

## Vérification
- Chaque connecteur est actif dans l'état Composio.
- L'utilisateur a confirmé le compte correct pour chaque connexion.
- Comptes identifiés par adresse, sans alias.
- Connexions en attente supprimées.
