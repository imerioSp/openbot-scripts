---
name: checklist-uscita-distrokid
description: >-
  Utilise-la chaque fois que tu prépares ou envoies une sortie sur DistroKid (single ou album)
  depuis le navigateur : checklist fixe des champs, erreurs de validation déjà vues et comment
  les éviter, le tout en une seule session.
---
# Checklist sortie DistroKid

Règle d'or : n'envoie jamais et ne modifie rien sur DistroKid sans avoir montré à l'utilisateur un aperçu complet et reçu son ok explicite dans le chat. N'invente jamais de données : si un champ manque, demande-le.

## 0. Avant d'ouvrir le navigateur
1. Récupère le master (WAV, mieux à 24 bits) et la pochette (3000x3000 JPG/PNG) depuis la livraison, par exemple depuis une archive cloud, et télécharge-les sur l'ordinateur.
2. Utilise la pochette **sans texte** si celle avec texte contient des mentions comme "INSTRUMENTAL", des genres, des URL ou des logos : DistroKid et les stores la refusent.
3. S'il s'agit de la traduction ou du cover d'une chanson d'autrui : arrête-toi et préviens l'utilisateur s'il manque le permis de l'éditeur. Pas de Content ID sans permis.
4. Pas de marques ou noms de tiers (jeux vidéo, marques, artistes) dans le titre et les métadonnées.
5. Prépare l'aperçu avec tous les champs ci-dessous et fais-le approuver en un seul message, en numérotant les questions ouvertes.

## 1. Champs obligatoires (aperçu)
- **Artiste** : artiste existant sur le profil DistroKid ; label déjà enregistré.
- **Titre** : exact, sans "(Instrumental)" ou similaire si non demandé.
- **Date de sortie** : celle indiquée par l'utilisateur (au moins 1-2 semaines à l'avance pour les pitches).
- **Stores** : de règle tous, **sauf Beatport, qui doit toujours être décoché** (Beatport supprime les morceaux AI pour sa politique). Ne modifie pas les sorties déjà envoyées.
- **Langue** : demande-la ; pour un instrumental il faut quand même choisir une langue.
- **Genre principal et secondaire** : doivent exister dans la liste DistroKid. Si un genre n'existe pas, utilise le genre admis le plus proche. **Si tu choisis Electronic comme secondaire, le sous-genre est obligatoire**.
- **Instrumental oui/non** et **texte explicite oui/non** : jamais instrumental et explicite ensemble (DistroKid bloque l'envoi). Instrumental = explicite Non.
- **Crédits** : auteur/songwriter avec le prénom et le nom réels tels que l'utilisateur les donne ; crédits Apple Music (Performer avec instrument et Producer) remplis, sinon un avertissement apparaît.
- **Déclarations AI** : personne de l'artiste (humaine ou AI, demander : le défaut est humaine), musique AI, audio entièrement AI, **flag AI de la pochette** si la pochette est générée.
- **Déclarations des stores** : certaines plateformes demandent des déclarations supplémentaires sur les droits. Elles doivent être redemandées à chaque sortie : un ok passé ne vaut pas pour la suivante.
- **Extras payants** : tous désactivés (Content ID, extras de reconnaissance, services payants, etc.).
- **Total** : doit être à 0 dans la devise du profil, sauf coûts approuvés par l'utilisateur.

## 2. Remplissage en une seule session navigateur
1. Login avec les identifiants enregistrés ; si un code 2FA arrive, laisse-le à l'utilisateur pour l'entrer. Ne contourne pas un captcha.
2. Ouvre le formulaire d'upload et remplis tout en un seul passage, avec screenshot du formulaire avant l'envoi. Vérifie dans le screenshot que Beatport soit décoché.
3. Coche uniquement les déclarations approuvées. Si un champ requiert un choix non approuvé, arrête-toi et demande.
4. Après l'ok final, envoie. Si une offre d'amélioration audio payante apparaît, choisis d'utiliser les originaux.
5. Si la validation échoue, lis l'erreur, corrige uniquement les champs déjà approuvés, sinon demande.

## 3. Erreurs déjà rencontrées
| Erreur | Comment l'éviter |
|---|---|
| Genre secondaire Electronic sans sous-genre | Choisis immédiatement le sous-genre |
| Instrumental + explicite | Instrumental = explicite Non |
| Personne artiste laissée "humaine" par défaut | Demande toujours humaine ou AI |
| Avertissement crédits Apple Music | Remplis Performer et Producer |
| Déclarations des stores non cochées | Demande-les dans l'aperçu |
| Upsell audio payant | Utilise les originaux |
| Pochette avec texte | Utilise la version sans texte |
| Morceaux AI supprimés de Beatport | Beatport décoché à chaque nouvelle sortie |

## 4. Après l'envoi
- Sauvegarde le screenshot de la confirmation, l'identifiant de la sortie et le lien public si disponible.
- Communique à l'utilisateur la date, le nombre de stores, le total et le lien.
- Préviens celui qui a livré le morceau avec un seul message.
