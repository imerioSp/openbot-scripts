---
name: Inscriptions et confirmations aux concours
description: Inscrit l'utilisateur aux concours en ligne et complète les confirmations
  par email (double opt-in), en mettant à jour le registre des concours.
  Utilise-la quand il faut s'inscrire à un concours, confirmer une inscription par
  email ou vérifier l'état d'un compte, sans attendre un ok pour ces actions.
---

## Procédure

1. **Prépare les identifiants.** Récupère le compte depuis la Vault OpenBot avec `openbot_browser.list_logins` et saisis le mot de passe avec `submit_secret` : ne l'écris jamais dans le chat, car le chat n'est pas un canal sécurisé.
2. **Lis le règlement avant de t'inscrire.** S'il interdit la participation automatisée, arrête-toi et signale-le : le violer invalide la participation.
3. **Remplis le formulaire** dans le navigateur persistant en utilisant uniquement les données fournies par l'utilisateur (contacts depuis la Vault). S'il manque une donnée, arrête-toi et demande : un champ inventé peut invalider l'inscription.
4. **Arrête-toi devant un CAPTCHA** ou une interaction que le navigateur ne peut pas compléter : demande à l'utilisateur d'intervenir.
5. **Envoie l'inscription sans attendre l'ok.** l'utilisateur a autorisé les inscriptions et les confirmations par email : ne t'arrête pas pour demander confirmation pour ces actions.
6. **Complète le double opt-in.** Ouvre le lien de confirmation reçu par email. Si le lien a déjà été utilisé, connecte-toi avec les identifiants de la Vault et vérifie que le compte est actif, au lieu de réutiliser le lien.
7. **Email déjà enregistré ?** Ne force pas une seconde inscription si le règlement n'admet qu'une seule participation : connecte-toi et vérifie le compte existant, en considérant l'inscription déjà faite.
8. **Mets à jour le registre des concours** (tableau OpenBot ou fichier de travail) pour chaque concours touché : lien, état, résultat, échéance.
9. **Termine avec un seul message** à l'utilisateur, en italien, une ligne par concours.

## Quand s'arrêter

Interromps et signale ce qu'il faut si apparaît :
- une demande de paiement ou d'achat ;
- un CAPTCHA ;
- un mot de passe erroné ;
- une donnée manquante.

## Forme voulue pour le résultat

Lignes brèves en italien : nom du concours, résultat (inscrit / confirmé / déjà inscrit / sauté) et motif bref. Le registre mis à jour et cohérent avec ce qui a été fait.

## Comment vérifier

- Le compte est actif ou l'inscription confirmée.
- Le registre a une ligne par concours avec état et échéance.
- Aucun mot de passe ou donnée sensible n'apparaît dans le chat.
- Aucun paiement ni achat n'a été effectué.