---
name: Profil données personnelles pour formulaires
description: Remplit les formulaires avec les données personnelles déjà enregistrées dans le Vault OpenBot au lieu de les demander à chaque fois. Utilise-la pour les inscriptions, concours, checkout et formulaires qui demandent nom, prénom, code fiscal, téléphone, adresse ou email.
---

# Profil données personnelles pour formulaires

## Objectif
Utiliser les données déjà connues de l'utilisateur, en ne demandant que ce qui manque vraiment.

## Procédure
1. Avant d'écrire dans le chat, cherche dans le Vault : `openbot_browser.list_vault_items` et choisis l'item `contact` qui correspond à la personne ou au compte du formulaire.
2. Mappe les champs du formulaire sur les données du Vault : nom, prénom, code fiscal, téléphone, email, adresse, CAP, ville, province, pays.
3. Si un champ manque dans le Vault, avant de le demander cherche dans les mémoires durables déjà enregistrées (`openbot.search_memories`, par exemple «date de naissance», «sexe») : si la donnée est là, utilise-la sans la redemander à l'utilisateur.
4. Si le champ manque aussi là, ne l'invente pas et ne le déduis pas : utilise `openbot_browser.request_vault_item` avec `kind=contact` et les champs que tu connais, ou arrête ce formulaire et rapporte en une ligne le champ manquant.
5. Remplis le formulaire avec `openbot_browser` sur l'onglet ouvert. Ne colle pas de données personnelles dans le chat, dans des tableaux partagés ou dans des fichiers partagés.
6. Après le remplissage prends un snapshot et vérifie chaque champ. Avant l'envoi affiche la preview et demande confirmation, sauf quand l'utilisateur a déjà approuvé l'envoi ou que la routine le prévoit.
7. Si le site refuse une donnée, rapporte le message exact et ne réessaie pas des valeurs au hasard.

## Contraintes
- Une donnée du Vault ne se déplace jamais vers une autre app ou un autre compte sans nécessité.
- Ne sauvegarde pas de mot de passe, OTP ou code fiscal dans la skill, en mémoire ou dans un report.
- Si le Vault n'est pas disponible, dis-le et indique ce qu'il faut ; ne demande pas de données sensibles dans le chat.

## Vérification
- Chaque champ rempli vient du Vault, d'une mémoire déjà enregistrée ou de l'utilisateur à ce moment.
- Aucune donnée inventée.
- L'envoi a eu lieu seulement avec confirmation ou autorisation déjà donnée.