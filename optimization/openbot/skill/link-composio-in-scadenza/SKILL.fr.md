---
name: Lien Composio en expiration
description: "Gère les liens de connexion Composio expirés ou perdus : réutilise la connexion existante, en génère une nouvelle si nécessaire et la vérifie. Utilise-la quand un lien connect.composio.dev ne fonctionne plus ou qu'un compte n'apparaît pas connecté."
---

# Lien Composio en expiration

## Résultat

Le compte est connecté et vérifié, ou tu sais exactement ce qui manque. Les liens sont à usage unique et expirent en quelques minutes : ne les conserves pas et ne les renvoie pas tels quels.

## Procédure

1. Avant de générer quoi que ce soit, vérifie si la connexion existe déjà : `COMPOSIO_SEARCH_TOOLS` sur l'action à effectuer et vérification du compte actif.
2. Si la connexion existe, utilise-la. Un lien expiré ne signifie pas que le compte soit déconnecté.
3. Si elle manque vraiment, appelle `COMPOSIO_MANAGE_CONNECTIONS` pour le bon toolkit et obtiens un nouveau lien.
4. Livres un seul lien à la fois, en disant pour quel compte il sert et qu'il expire dans quelques minutes.
5. Quand l'utilisateur dit « fait », vérifie que la connexion est active avec un appel minimal réel.
6. Si le lien expire à nouveau, génères-en un autre sans répéter la même action échouée.
7. Avec plusieurs comptes du même service, distingue par adresse et connecte seulement celui que la tâche nomme.

## Contraintes

- Ne demande ni ne rapporte de clés ou de mots de passe dans le chat.
- N'utilise pas Composio pour GitHub quand le serveur MCP GitHub existe, sauf exception pour PR Approver.
- Ne déclare pas un compte connecté sans un appel de vérification réussi.

## Vérification

Un appel réel à l'outil avec ce compte répond sans erreur d'authentification.