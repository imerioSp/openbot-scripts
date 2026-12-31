---
name: Ricerca e iscrizione concorsi
description: Cherche des concours italiens ouverts avec inscription directe uniquement sur le site, les filtre en lisant le règlement et, avec l'accord permanent de l'utilisateur pour les inscriptions et confirmations, remplit le formulaire avec les données du Vault et enregistre le résultat et les échéances. Utilise-la pour la recherche et l'inscription quotidiennes aux concours (pas pour le catalogue public il progetto).
---

# Recherche et inscription aux concours

## Procédure

1. **Récupère les données utilisateur depuis le Vault contacts** (nom, email, téléphone, adresse, date de naissance si disponible).
   - S'il manque une donnée requise par le formulaire, arrête-toi et demande-la : un formulaire avec des données inventées est une inscription erronée.
   - Ne sauvegarde pas de données personnelles dans le chat ou dans le registre au-delà du strict nécessaire.

2. **Cherche les concours ouverts en Italie** avec navigateur ou recherche web. Pour chacun rassemble : prix, prérequis, échéance, lien direct et lien vers le règlement.

3. **Filtre dès la phase de recherche** :
   - Inclue uniquement les concours avec inscription directe sur le site de l'organisateur.
   - Exclue toujours ceux qui exigent des interactions sur Instagram ou Facebook (follow, commentaires, DM, Story, like) : le bot ne peut pas les compléter.
   - Écarte ceux avec achat obligatoire et les suspects (demande de paiement, phishing, newsletter obligatoire).

4. **Lis le règlement en entier** avant de proposer un concours. Points de décision :
   - S'il interdit la participation automatisée, n'inscris pas : signale-le seulement comme participation manuelle.
   - Si un achat est requis ou si le règlement n'est pas consultable en entier, écarte.
   - Si des données ou documents manquants sont requis, arrête-toi et demande.
   - Si les consentements marketing/profilage sont facultatifs, laisse-les désactivés (NON) sauf demande explicite de l'utilisateur.

5. **Envoie la liste à l'utilisateur** (5-10 concours) avec prix, prérequis, échéance et lien. Pour les inscriptions et les confirmations email, procède sans attendre un nouvel ok (accord permanent de l'utilisateur), sauf paiements, achats ou données manquantes.

6. **Ouvre le formulaire et remplis-le** avec les données du Vault. Remplis seulement les champs requis, sans inventer ni déduire de valeurs.

7. **Avant l'envoi, vérifie la capture/snapshot du formulaire rempli.** Si l'utilisateur a déjà donné l'accord permanent pour les inscriptions ou si la routine le prévoit, envoie sans demander de confirmation supplémentaire. Arrête-toi seulement pour paiements, achats, CAPTCHA, mots de passe ou données manquantes.

8. **Envoie l'inscription.** Si un CAPTCHA ou un blocage anti-bot apparaît, arrête-toi, envoie la capture et demande à l'utilisateur de la compléter : ne tente pas de le contourner.

9. **Gère le double opt-in** : si après l'envoi un email de confirmation arrive, ouvre le lien depuis la boîte indiquée par l'utilisateur et confirme sans demander d'ok. Préviens si le navigateur est côté serveur et non sur le PC de l'utilisateur.

10. **Mets à jour le registre** (`concorsi-registro.md`) pour chaque concours touché : nom, lien, statut (proposé/rempli/envoyé/confirmé/écarté), résultat, échéance, consentement choisi, prochaine action.

## Comment l'utilisateur veut le résultat

- Écris en italien, avec les horaires dans le fuseau Europe/Rome.
- Liste brève et ordonnée, avec lien et prérequis en évidence ; pas de murs de texte.
- Un seul message par mise à jour, sans répéter ce qui a déjà été dit.
- Ne signale pas plus de concours exigeant des réseaux sociaux.
- Arrête-toi et demande seulement pour paiement, achat, CAPTCHA, mot de passe ou donnée manquante ; n'ouvre pas de tours de confirmations inutiles.

## Vérification finale

- Chaque concours proposé a un règlement lu et un lien direct.
- Aucun envoi avec paiement/achat ; aucune donnée inventée.
- Le registre est mis à jour pour chaque concours touché.
- S'il manque une donnée ou s'il y a un CAPTCHA, le chat contient une question, pas une inscription.
