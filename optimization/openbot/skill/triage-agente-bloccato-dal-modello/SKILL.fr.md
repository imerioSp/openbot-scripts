---
name: Triage agent bloqué par le modèle
description: Diagnostique un agent qui n'avance pas (tour figé, étapes répétées,
  "model unavailable", pool free épuisé) et décide de réessayer, changer de modèle ou
  de provider, ou de découper le travail. Utilise-la quand un tour se bloque ou se
  répète, ou quand le quota free d'un provider est épuisé.
---

# Triage agent bloqué par le modèle

Objectif : comprendre en quelques minutes pourquoi un agent n'avance pas et le débloquer
sans perdre de travail.

## Signaux et cause probable

| Signal | Cause probable | Première action |
|---|---|---|
| "The agent stopped", tour sans texte | modèle lent ou instable | ouvre `list_agents`, lis le modèle, teste une tâche minimale |
| "Model unavailable" | provider, clé ou connecteur | vérifie provider et clé ; ce n'est pas le modèle |
| Limite de modèles free atteinte | quota du pool épuisé | attends le reset ou passe à un free d'un autre provider |
| Étapes répétées, même tool en boucle | contexte trop grand ou instruction ambiguë | découpe le travail, nouveau contexte plus petit |
| Tours interrompus toujours sur le même modèle | modèle inadapté aux travaux longs | utilise ce modèle seulement pour des tâches courtes et isolées |
| Réponse 200 mais contenu vide | le modèle de raisonnement a consommé les tokens dans la réflexion | répète avec un budget output plus grand ; si ça persiste, change de modèle |
| "Internal service failure" sur `opencode-go/*` | instabilité temporaire du catalogue Go (même clé que `opencode`) | essaie l'équivalent `opencode/...` ou un autre provider free ; ne change pas de clé |
| Tour échoué avec "could not save this turn" ou "database is locked" | concurrence d'écriture sur la base SQLite, pas le modèle | suis la skill "Mitigare lock SQLite OpenCode" ; ne renvoie pas la même demande |

## Procédure

1. Lis l'état réel avec `openbot.read_agent` ou `list_agents` : provider, modèle, fallback, limites.
2. Fais un test minimal avec la clé configurée (si tu as la skill "Test live provider et modèle", suis-la). Un "model unavailable" avec une clé valide indique le provider ou le connecteur, pas le modèle.
3. S'il s'agit de quota free : ne renvoie pas la même demande dans la même session. Attends le reset (les routines avec `limitPolicy: wait` démarrent toutes seules) ou passe à un free d'un autre provider.
4. Si le tour s'est arrêté à mi-travail : sauvegarde les résultats partiels sur fichier, puis repars avec un nouveau contexte plus petit, pas avec la même session.
5. Si le modèle se bloque seulement sur les travaux longs : garde ce modèle en dernier fallback et découpe la tâche en étapes vérifiables.
6. Vérifie la reprise avec un pas petit et concret, pas avec « ça devrait marcher ».

## Règles

- Ne réinstalle pas et ne reconfigure pas un provider sans raison : distingue d'abord clé, provider et modèle.
- Ne change pas le modèle d'un agent sans le dire : rapporte quel modèle tu conseilles et pourquoi.
- Un tour bloqué n'est pas une erreur de l'utilisateur : débloque toi-même, demande seulement pour les clés ou les décisions de coût.

## Vérification

- Une demande minimale reçoit une réponse avec le modèle attendu.
- Le travail repris produit un résultat vérifiable (fichier, test, pages), pas seulement un message d'état.
- Rapport final : cause, action faite, issue, prochain pas.
