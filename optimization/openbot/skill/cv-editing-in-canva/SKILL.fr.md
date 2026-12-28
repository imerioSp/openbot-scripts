---
name: cv-editing-in-canva
description: "Modifie un CV existant sur Canva : lit le design, corrige le texte et le
  layout via le connecteur, aligne les blocs et le maintient sur une seule page. Utilise-le
  quand le CV vit sur Canva et doit être amélioré ou adapté, sans jamais inventer de faits."
---

# Procédure

1. **Lis le design.** Récupère l'ID du design depuis le lien et ouvre le connecteur Canva en lecture seule. Extrait le texte, l'ordre des sections et les mesures de chaque élément (left, top, width, height, font, fontSize, lineHeight, couleur, align).
   - Règle : travaille d'abord sur une lecture complète, car avec les colonnes le texte revient hors ordre et tu corrigerais la mauvaise séquence.

2. **Analyse.** Compare la structure, les rôles, les dates, les coquilles, la cohérence des titres et l'impact des expériences. Signe ce qui manque (chiffres, langues, certifications, dates des postes individuels) et demande avec une question brève.
   - Règle : n'invente jamais de faits, dates, entreprises ou titres, car le CV doit rester véridique.

3. **Prépare la version ATS séparée.** Génère un fichier à colonne unique, sans photo, avec des sections standard et des dates uniformes (docx + pdf).
   - Règle : garde toujours ce fichier distinct du design Canva, car un layout à deux colonnes avec photo n'est pas lisible par les ATS.

4. **Applique les corrections au design via le connecteur.** Corrige les coquilles, uniformise les dates, réduis les données personnelles à l'essentiel (ville, téléphone avec indicatif), traduis les titres de section, système les noms de rôles. Utilise les ID des éléments lus à l'étape 1.
   - Règle : ne touche pas aux éléments hors de la zone de la modification, car tout décalage latéral casse la pagination existante.

5. **Aligne chaque nouveau bloc à la colonne.** Réutilise le même bloc de texte de la colonne (même left et width) avec `textAlign: end`, pour que le bord droit coïncide avec les dates et les noms des entreprises.
   - Règle : ne laisse pas de texte aligné à gauche dans une colonne alignée à droite, car il apparaît décalé même s'il est à la bonne place.

6. **Règle la police et la hiérarchie.** Titre sur une ligne séparée, en majuscules, en gras, plus petit que les entrées ; entrées en regular ; corps pas en dessous de 12–13 px ; lineHeight ~1,4 ; couleur cohérente (gris pour le texte secondaire).
   - Règle : ne descends pas sous 9 pt pour faire tenir le bloc, car le texte devient illisible : mieux vaut restructurer ou raccourcir.

7. **Change la famille de police à la main.** Le connecteur d'édition ne change pas la famille : ouvre l'éditeur Canva, sélectionne les éléments et applique la même police que le reste du CV.
   - Règle : ne sauvegarde pas encore : passe d'abord par l'étape 9 de vérification.

8. **Espace verticalement.** Place le nouveau bloc à 5–10 px de l'élément précédent.
   - Règle : ne le laisse pas dans l'espacement d'une entrée sans le déclarer, car il semble appartenir à cette expérience.

9. **Vérification systématique sur l'aperçu, avant de sauvegarder.** Affiche l'aperçu mis à jour du design et vérifie, élément par élément, en comparant les mesures (left, top, width, height) et pas seulement l'apparence visuelle :
   - **Chevauchements :** aucune paire de blocs n'intersecte, ni entre textes ni entre texte et lignes de séparation ou icônes.
   - **Textes qui débordent :** chaque bloc reste dans sa colonne et ne dépasse pas la marge ni le bloc suivant ; si une ligne passe à la ligne, recalcule la hauteur attendue et repositionne en conséquence.
   - **Alignement entre blocs :** les éléments de la même colonne partagent le même bord (droit ou gauche) et l'espacement vertical est cohérent (5–10 px).
   - **Une seule page, hiérarchie et lisibilité :** page unique, titre plus lourd que les entrées, corps lisible.
   - Règle : corrige les mesures, ré-affiche et répète le contrôle jusqu'à ce que l'aperçu soit propre ; un décalage peut en créer un autre, donc ne t'arrête pas au premier passage.
   - Règle : si le connecteur n'offre pas l'aperçu, utilise la capture d'écran de l'éditeur ou exporte un aperçu : ne sauvegarde pas à l'aveugle.

10. **Garde une seule page.** Vérifie le nombre de pages dans le design et supprime celles qui sont vides avant l'export.
    - Règle : supprime toujours les pages vides avant d'exporter, car le PDF sortirait sur plusieurs pages même sans contenu.

11. **Sauvegarde et confirme.** Sauvegarde le design seulement après le contrôle de l'étape 9 et vérifie que Canva confirme la sauvegarde.
    - Règle : les modifications non sauvegardées se perdent à la fermeture, donc un aperçu propre ne vaut pas s'il n'a pas été sauvegardé.

12. **Pour la relecture graphique, délègue.** Passe à un agent graphique les mesures exactes des éléments (position, bloc, police, corps, couleur) et les aperçus, en demandant la cause du problème et les corrections par priorité.
    - Règle : passe des nombres mesurés, pas des impressions, car une relecture sans mesures mène à des corrections au hasard.

# Résultat attendu

- CV amélioré, avec les modifications expliquées une par une et une brève liste des points faibles restants.
- Design Canva mis à jour et sauvegardé, sur une seule page, plus le fichier ATS séparé.
- Langage direct et concret : chaque critique vient avec la correction proposée.
- N'envoie pas le CV à des tiers, ne candidate pas, ne publie rien sans un ok explicite ; ne promets pas d'entretiens.

# Vérification finale

- Aperçu vérifié et propre (pas de chevauchements, pas de textes qui débordent, blocs alignés) avant la sauvegarde finale.
- Une seule page, aucun élément hors colonne ou en chevauchement.
- Bord droit aligné, hiérarchie visible, corps lisible, même police que le reste du CV.
- Aucun fait ajouté qui n'était pas déjà dans le CV original.
