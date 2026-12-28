---
name: Giocate quotidiennes concours
description: Effectue les jouées quotidiennes gratuites aux concours avec le navigateur persistant OpenBot, sans achats, gère les CAPTCHA avec le navigateur takeover et les confirmations par email, et rapporte les issues dans le chat. Utilise-le quand il y a des calendriers ou des tirages à jouer chaque jour.
---

## Procédure

1. Ouvre `openbot_browser` sur la session persistante et récupère les identifiants avec `list_logins` ; connecte-toi avec `submit_secret`. N'écris jamais de mot de passe, d'OTP ou de données sensibles dans le chat.
2. Lis le règlement du concours, s'il est disponible, pour connaître la limite de jouées et les conditions de participation.
3. Ouvre chaque site de la liste quotidienne et vérifie s'il y a une jouée disponible : pour les calendriers, ouvre le jour courant et lance le jeu ; pour les tirages, vérifie que le bouton de jeu soit actif.
4. Fais une seule jouée par site. Si le bouton est désactivé ou la limite déjà atteinte, marque `già giocato` et ne force en aucun cas.
5. Ignore les concours qui exigent follow, like, commentaire, DM ou Story sur Instagram ou Facebook.
6. Ne paie pas, n'achète pas, n'active pas de nouvelles newsletters et ne modifie pas les consentements marketing.
7. Si un CAPTCHA apparaît, arrête-toi sur ce site et demande à l'utilisateur de le résoudre avec le navigateur takeover sur l'onglet indiqué (tab_id ou titre) : ne tente pas de le contourner, car la session reste dans le navigateur et l'utilisateur voit la même page. Dès qu'il a fini, prends un snapshot frais de cet onglet, reprends au même point sans tout recompiler, vérifie l'issue et l'enregistrer.
8. Après l'envoi, si une confirmation par email est nécessaire (double opt-in), préviens l'utilisateur qu'il doit cliquer sur le lien dans sa boîte email et marque l'inscription comme incomplète tant qu'elle n'est pas confirmée : sans ce clic, l'inscription reste incomplète.
9. Si un mot de passe est erroné ou une donnée manque, arrête-toi sur ce site et rapporte ce qu'il faut pour continuer.
10. Remplis les formulaires uniquement avec les données fournies par l'utilisateur (contacts depuis le Vault OpenBot). N'invente pas et ne déduis pas les données manquantes.
11. Avant l'envoi, vérifie la capture/snapshot du formulaire rempli. Si la jouée est autorisée par la routine ou par l'utilisateur, procède sans demander une autre confirmation ; arrête-toi seulement pour paiement, achat, CAPTCHA, confirmation email, mot de passe ou donnée manquante que seul l'utilisateur a. Ne paie jamais et n'achète jamais.
12. Envoie les captures des formulaires remplis et des issues directement dans le chat quand elles servent à éclaircir l'issue ou un blocage.
13. Mets à jour le registre des concours (tableau OpenBot ou fichier dans le dossier de travail) s'il existe, avec lien, état, issue et échéance.
14. Termine avec un seul message en italien : une ligne par concours avec `vinto` / `non vinto` / `già giocato` / `saltato` / `in attesa di conferma email` / `bloccato` et le motif bref. S'il n'y a rien à jouer, n'écris rien.

## Résultat attendu

- Un seul message final en italien, synthétique, avec une ligne par concours et l'issue.
- Captures des issues jointes dans le chat quand utiles.
- Aucun paiement ni achat.
- Registre des concours mis à jour, s'il existe.
- Aucune donnée sensible, mot de passe ou clé dans le chat.
- Les CAPTCHA résolus avec le navigateur takeover et les confirmations email suivis jusqu'à la clôture.

## Vérification

- Vérifie que chaque concours ait une ligne avec issue et motif.
- Compare les issues rapportées avec les captures et avec le registre.
- Si un site est bloqué, la ligne doit indiquer ce qu'il faut pour le débloquer.
- Après un CAPTCHA résolu, vérifie avoir pris un snapshot frais et avoir enregistré l'issue.
- Pour chaque double opt-in, vérifie que l'inscription soit marquée incomplète tant que l'utilisateur ne confirme pas le clic sur l'email.
