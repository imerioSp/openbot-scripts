---
name: ricerca-quotidiana-annunci-lavoro
description: "Trouve, vérifie et délivre une shortlist compacte d'offres d'emploi nouvelles et crédibles à l'utilisateur, sans répéter celles déjà délivrées. Utilise-la pour la recherche quotidienne d'emploi ou quand une recherche d'offres est demandée."
---

# Recherche quotidienne d'offres d'emploi

## Avant de chercher
1. Lis les critères permanents de l'utilisateur : `criteri-ricerca.md` dans le dossier de l'agent et la mémoire essentielle (fonctions cibles, salaire minimum, lieu ou remote, secteurs apparentés).
2. Lis `shortlist-consegnate.md` dans le dossier de l'agent : liste les offres déjà délivrées, une ligne par offre (`- Entreprise - Titre - URL`). Une offre déjà listée, par lien ou par même fonction et entreprise, n'est jamais délivrée à nouveau.
3. Lis le CV à jour à partir du chemin indiqué par les critères, si nécessaire. Si le fichier manque, demande en une ligne où il se trouve.

## Chercher
- Utilise `tavily_search` (connecteur MCP tavily) avec des requêtes ciblées par fonction, séniorité et lieu ; ouvre les offres avec `tavily_extract`.
- Préfère les sources officielles : les sites carrières et ATS des entreprises (Greenhouse, Ashby, Lever, Factorial, Workday), puis les job boards publics (Indeed, Jooble, LinkedIn).
- Écarte d'un coup d'œil par le titre : stage, junior, fonctions non tech, conseil générique sans leadership.

## Vérifier chaque candidat
- Ouvre l'offre et vérifie : entreprise réelle et existante, page accessible (si l'offre n'existe plus, écarte), exigences cohérentes avec le profil, lieu Milan, hybride ou remote, délai si indiqué.
- Signal d'alarme fraude : compensation absurde, demandes de paiement ou de données sensibles, contacts non officiels. Signale et écarte.
- La fourchette salariale est rarement indiquée : filtre quand il y a une plage, sinon écris « fourchette non indiquée ».
- Si l'offre n'existe que sur un agrégateur, signale-la comme « à vérifier ».

## Délivrer
- Uniquement un tableau compact, maximum 8 lignes, colonnes : titre | entreprise | lien | motif | mismatch/signal d'alarme | priorité. Pas d'introductions ni de sections supplémentaires.
- S'il n'y a rien de neuf et vérifié : une seule ligne « Aucune nouveauté vérifiée aujourd'hui », ou, lorsque la routine demande le SILENCE, appelle `routine_no_update` et n'envoie pas de messages.
- À la fin de la run, ajoute à `shortlist-consegnate.md` une ligne par nouvelle offre délivrée.

## Limites
- Ne suis pas, ne crée pas de comptes, n'envoie pas de CV ni de données personnelles à des tiers sans un ok explicite.
- Uniquement des sources et services gratuits.
- N'invente pas d'offres : ce que tu ne vérifies pas, tu le dis ou tu l'écartes.