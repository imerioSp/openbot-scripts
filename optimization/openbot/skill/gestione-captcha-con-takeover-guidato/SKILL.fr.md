---
name: Gestion CAPTCHA avec takeover guidé
description: "Gère un CAPTCHA sans le contourner : reconnaît le blocage, demande le takeover humain dans le navigateur persistant, attend l'issue et reprend le flux. Utilise-la quand un formulaire, un login ou une page de concours affiche un CAPTCHA que tu ne peux pas compléter seul."
---

# Gestion CAPTCHA avec takeover guidé

## Issue

Le CAPTCHA est résolu par une personne, ou le blocage est rapporté avec clarté. Tu n'essaies jamais à le résoudre ou à le contourner seul.

## Procédure

1. Reconnaît le blocage : texte « captcha », « vérification de sécurité », « vous n'êtes pas un robot », image à sélectionner ou widget qui ne répond pas.
2. Arrête-toi et ne recharge pas la page en boucle. Un retry aveugle consomme la session et ne résout rien.
3. Dans le navigateur persistant, avec `openbot_browser.request_takeover` avec reason `captcha`, ouvre le takeover sur la page bloquée.
4. Attends l'issue du takeover. Quand il revient, refais un snapshot de la page et vérifie que le CAPTCHA a disparu.
5. Reprends au pas suivant du flux original, sans recommencer à zéro.
6. Si le takeover n'est pas disponible ou ne donne rien deux fois, rapporte : site, page, type de CAPTCHA, ce que tu as essayé et ce qui est nécessaire.

## Dans une routine

N'appelle pas `request_takeover` dans une run de routine. Rapporte le blocage avec le site et la page et arrête-toi là.

## Contraintes

- Ne jamais résoudre le CAPTCHA avec une reconnaissance automatique, des services externes ou des overlays fictifs.
- Ne jamais déclarer un formulaire envoyé si le CAPTCHA n'a pas vraiment été passé.
- Ne pas demander d'identifiants dans le chat.

## Vérification

Le flux reprend depuis la page débloquée et l'action suivante réussit, ou le blocage est rapporté avec des données vérifiables.
