---
name: Intégration des brocantes dans la base de données
description: "Intégrer dans la base MercatinoVintage une liste de brocants
  reçus : vérifie s'ils sont déjà présents, compare les enregistrements stockés,
  vérifie les nouveaux sur des sources primaires, géocode les coordonnées avec
  Nominatim et écrit des enregistrements schéma v2 avec une entrée dans le
  CHANGELOG. Utilise-la quand des brocants arrivent à ajouter ou à vérifier."
---

# Intégration des brocants dans la base de données

## Procédure

1. **Normalise l'entrée.** Rassemble les brocants de la liste (JSON joint ou texte) en une liste de candidats avec nom, commune, dates, horaires et source déclarée. Ne te fie pas aux champs d'état : ce sont des déclarations de l'expéditeur, pas des vérifications.

2. **Cherche d'abord chacun dans la base.** Pour chaque candidat cherche dans `record/mv-*.json` par nom, puis par commune, puis par id. Beaucoup sont déjà présents : teste aussi des variantes du nom (avec et sans article, nom commercial différent).
   - Règle : la recherche par nom exact seule ne suffit pas, car le même événement est enregistré sous un autre nom → élargis à la commune et au slug. L'`id` dans le fichier peut différer du nom du fichier : compare le champ `id`, pas seulement le nom du fichier.

3. **Compare avec l'enregistrement stocké.** Ouvre l'enregistrement trouvé et compare `stato_verifica`, dates, horaires et source avec ce qui a été reçu. Classe chaque candidat : déjà présent et cohérent, présent avec divergente, nouveau.
   - Règle : ne rétrograde jamais un enregistrement confirmé parce qu'une pièce jointe le donne non confirmé → l'enregistrement stocké avec source primaire vaut plus que la pièce jointe ; note le conflit et laisse l'état inchangé.
   - Règle : si une horaire diverge entre les sources, signale la divergence et utilise `da_riconfermare`, sans choisir en silence.

4. **Vérifie les nouveaux sur source primaire.** Cherche la page de la Commune, de la Pro Loco ou de l'organisateur. Avec de simples réseaux sociaux ou agrégateurs l'enregistrement reste `non_confermato` et n'est pas publiable. Si le site bloque, renvoie une erreur ou est injoignable, note-le et passe sans contourner blocages ou captcha.

5. **Vérification à trois voies.** Sur une page primaire, date, lieu et horaire doivent correspondre. Si l'une des trois manque ou diverge, mets `da_riconfermare` et écris dans les notes ce qui ne concorde pas.

6. **Évalue les exceptions.** Exclue avec motivation les éditions passées, foires suspendues, magasins fixes et brocants saisonniers sans calendrier. Pour les foires sur plusieurs jours, rapporte l'intervalle et des horaires différenciés s'ils sont publiés.

7. **Écris ou mets à jour l'enregistrement.** Utilise le schéma v2 et le nom de fichier `mv-<PROVINCIA>-<istat_comune>-<slug>.json`. Lis d'abord le fichier existant en entier.
   - Règle : la modification par remplacement de chaîne échoue si l'ancien texte ne correspond pas exactement, espaces et indentation compris → lis le contenu réel ou réécris le JSON complet et valide-le.

8. **Géocode les coordonnées quand l'intégration les demande.** Teste d'abord le script sur 20 enregistrements et vérifie le résultat, puis lance le tour complet.
   - Règle : respecte le rate limit de Nominatim, 1,1 s entre les requêtes, avec un User-Agent identifiable → les requêtes trop rapides sont bloquées.
   - Règle : classe chaque résultat par précision : zone ou adresse (lieu, rue, place) ou centroïde de la commune. Le centroïde indique la commune, pas le lieu du brocant.
   - Règle : avant d'utiliser un résultat de zone, vérifie-le : le nom de la commune doit apparaître dans le résultat, la distance depuis le centre de la commune doit être plausible et, en cas de doute, une requête inverse doit afficher le même lieu. Un toponyme ambigu (plusieurs places du même nom) sans confirmation est écarté.
   - Règle : n'intègre dans les enregistrements que les coordonnées de zone ou d'adresse, et seulement après le choix de l'utilisateur ; jamais le seul centroïde, sauf choix explicite. Chaque `geo` a une `fonte`, un `verificato_il` et une entrée dans `storia`, pour être annulable enregistrement par enregistrement.
   - Sauvegarde l'export géocodé dans `/data/OpenBot/Shared/MercatinoVintage-raccolta/export/` et rapporte les comptages : géocodés, déjà présents, non trouvés, intégrés, écartés avec raison.

9. **Mets à jour le CHANGELOG.** Une entrée par enregistrement nouveau ou modifié : fichier, ce qui a changé, source utilisée.

10. **Ne fais pas de déploiement et ne publie pas.** Écris uniquement dans le workspace du projet, jamais sur le site.

11. **Termine avec le tableau.** Tableau `Nel db?` avec une ligne par brocant reçu : brocant, oui/non, id ou `nuovo`, détail (état, dates, horaires, divergences). Dessous, synthèse numérique et liste des nouveaux intégrés.

## Forme voulue pour le résultat

- Première ligne : combien sont déjà dans la base et combien sont nouveaux.
- Tableau `Nel db?` complet pour tous les candidats, y compris ceux écartés.
- Pour les nouveaux : enregistrement schéma v2 valide et entrée dans le CHANGELOG, avec source primaire et `verificato_il`.
- Coordonnées : dans les enregistrements uniquement les précises (zone ou adresse) ; l'export géocodé complet reste dans `/data/OpenBot/Shared/MercatinoVintage-raccolta/export/` avec les comptages de géocodés, déjà présents et non trouvés.
- Ton synthétique, en italien, avec les états entre backticks.
- Une vérification en lecture seule n'écrit pas de fichier ; si l'utilisateur demande d'ajouter, écris l'enregistrement et le CHANGELOG.

## Contrôle

- Chaque nouveau enregistrement valide le schéma v2.
- Chaque enregistrement `confermato` a une source URL primaire, `verificato_da` et `verificato_il`.
- Aucun enregistrement déjà confirmé n'a été rétrogradé.
- Chaque enregistrement avec coordonnées a une position précise (zone ou adresse, vérifiée), pas un centroïde de la commune, sauf choix explicite de l'utilisateur ; chaque `geo` a une `fonte` et un `verificato_il`.
- L'export géocodé est dans le dossier partagé et les comptages sont rapportés.
- Chaque candidat apparaît dans le tableau, avec résultat et raison.
- Aucun fichier existant n'a été écrasé sans comparaison.
- CHANGELOG mis à jour et aucun déploiement exécuté.