---
name: coût-en-tokens-des-routines
description: "Décide où faire tourner les routines d'un agent pour réduire le coût en
  tokens : [redacted] chat principal, thread et agent dédié, en tenant compte des permissions
  d'envoi et du nettoyage du thread. Utilise-la quand une routine tourne sur un chat déjà long
  ou quand quelqu'un demande s'il vaut la peine de créer un agent dédié."
---

# Coût en tokens des routines

## Procédure
1. Récolte les faits avant de conseiller : pour chaque routine note la fréquence, ce qu'elle doit faire (envoyer des messages à d'autres agents, lire des profils, lire des transcripts) et où elle tourne (chat principal, thread, agent dédié).
2. Estime le coût par run comme la taille du contexte de départ : une routine sur le chat principal repart de tout le chat, donc elle coûte plus cher au fur et à mesure que le chat grandit, même si la routine fait peu. Une routine hebdomadaire sur un chat long peut coûter plus qu'une quotidienne sur un thread court.
3. Avant de proposer un nouvel agent, évalue `runIn: "thread"` : déplace la routine dans son propre thread. Règle : préfère le thread quand les routines doivent seulement tourner et envoyer des messages, car un nouvel agent exige profil, modèle, MCP et permissions à configurer et maintenir.
4. Vérifie les permissions : si la routine doit envoyer des messages à d'autres agents, le thread doit avoir les permissions d'envoi ; sans elles, la routine tourne mais ne livre rien. Contrôle avant de dire que le thread suffit.
5. Planifie le nettoyage : un thread réutilisé grossit à chaque run et revient à coûter comme le chat principal. Règle : prévois une rotation ou un nettoyage périodique du thread, sinon l'économie disparaît.
6. Réduis d'abord la fréquence et le travail de la routine (cadence, instructions), puis déplace : moins de runs et contextes plus courts s'additionnent. Ne propose pas un agent dédié juste pour la fréquence.
7. Si la donnée qui décide manque (combien de temps le chat est vraiment long, combien de tokens par run), demande cette donnée au lieu de deviner.

## Résultat
- Une recommandation unique et claire (thread, agent dédié, ou laisser où il est) avec la raison en 3-5 lignes.
- Les réserves qui changent le choix : permissions d'envoi, nettoyage du thread, quota du modèle.
- La donnée manquante, si le choix dépend d'une valeur inconnue.
- Écris en français, de façon concise, sans répéter le contexte que l'utilisateur a déjà donné.

## Vérification
- Après le déplacement, compare le contexte de départ par run avant et après (taille du thread contre chat principal).
- Contrôle que les routines ont toujours les permissions d'envoi et que le thread ne grossisse pas sans nettoyage.
