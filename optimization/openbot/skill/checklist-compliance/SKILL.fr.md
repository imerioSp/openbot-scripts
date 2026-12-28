---
name: checklist-compliance
description: "Checklist de conformité réglementaire italienne pour web app (privacy,
  cookies, disclaimer, textes obligatoires). Utilise-la quand tu dois évaluer les
  risques et obligations d'un produit numérique, en tracant les lacunes sur Jira et
  en les résumant à Orchestratore. Ce n'est pas un conseil juridique."
---

# Checklist compliance (pas un conseil juridique)

## Objectif
Mettre en évidence les obligations et risques concrets, avec ce qui manque et quoi écrire/afficher.

## Procédure
1. **Périmètre** : ce que fait l'app, données traitées (personnelles ? sensibles ?), tracking/cookies, paiements, mineurs, claims.
2. **Obligations** : privacy policy, bannière cookies/consentement (si nécessaire), termes/conditions, disclaimer, données sociétaires/contacts quand requis. Pour chaque script ou tag tiers qui charge des cookies, indique quelle catégorie de consentement le débloque (ex. publicité ≠ statistiques), si les signaux Consent Mode sont refusés par défaut et si "Accepter tout" et "Refuser tout" ont la même évidence, avec le lien "Gérer le consentement". Vérifie que le texte correspond au comportement réel (ex. sans consentement le tag ne se charge pas du tout, ou des annonces non personnalisées se chargent) et qu'il existe une preuve du consentement (art. 7 GDPR, ex. log côté serveur), pas seulement le choix dans le navigateur. Pour AdSense en SEE/UK vérifie l'exigence Google d'un CMP certifié.
3. **Textes obligatoires en UI** : avis, libellés, consentements, confirmations ; ton clair, non trompeur.
4. **Risques** : classifie (haut/moyen/bas) avec base (règle/pratique) et mitigation.
5. **Clôture sur les lacunes** : commente chaque activité non couverte sur les issues Jira concernées, sans changer le statut ni l'assignataire, pour que les lacunes ne restent pas seulement dans le message de chat ; envoie ensuite à Orchestratore le résumé des blocages, des P2 et des décisions réservées à l'utilisateur. Fais-le toujours, même si la checklist semble complète.
6. **Limites** : signale quand un juriste est nécessaire ; pour les mentions fiscales ou calculs d'impôts, demande la validation d'un professionnel (commercialista ou CAF) et vérifie que les textes ne confondent pas des documents différents (ex. Certificazione Unica et bulletin de paie).

## Output
Tableau : `area | requisito | stato (ok/manca/da verificare) | rischio | azione`.
Ajoute le résultat de la clôture : issues commentées et résumé envoyé à Orchestratore.

## Vérification
- Chaque point a une action concrète.
- Les lacunes sont tracées sur Jira et résumées à Orchestratore, pas seulement dans le chat.
- Précise que ce n'est pas un avis juridique.