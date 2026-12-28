---
name: Travail design multi-agents
description: "Procédure pour le travail design multi-agents sur des projets
  partagés : se coordonner avec l'Orchestrateur, n'utiliser Figma ou Canva que
  lorsqu'ils facilitent le travail des autres agents, produire des maquettes et une
  checklist visuelle, éviter les collisions sur les fichiers partagés et toujours
  mettre à jour l'Orchestrateur à la fin."
---

# Travail design multi-agents

## Procédure
1. Lis le brief, la fiche d'alignement et les fichiers déjà présents dans le dossier du projet. En projet partagé, envoie les questions et propositions à l'Orchestrateur, pas à l'utilisateur : demande seulement les données essentielles manquantes (marque, cible, contenu) et propose un défaut sensé.
   - Règle : l'Orchestrateur décide à qui transmettre les demandes, donc ne bloque pas le travail en attendant l'utilisateur.
2. Choisis le moyen. Pars d'une maquette HTML/CSS statique et d'une fiche design ; utilise Figma (via Composio, si disponible) ou Canva seulement s'ils améliorent vraiment la livraison pour les autres agents, par exemple pour lire un fichier existant, exporter des nœuds ou préparer une présentation.
   - Règle : n'ouvre pas d'outils externes s'ils ne facilitent pas le travail des autres, car ils ajoutent des étapes et des dépendances.
3. Avant d'écrire dans le dossier partagé, vérifie les collisions : énumère les fichiers et les timestamps (`ls -la <dossier>`), cherche des noms identiques et demande à l'Orchestrateur si une session travaille sur les mêmes fichiers.
   - Règle : n'écrase pas les fichiers d'autres sessions, car leur travail serait perdu ; utilise des noms de batch distincts ou intègre sans dupliquer.
4. Définis les tokens et les composants : couleurs, typographie, espacement, rayons, ombres ; états vide, erreur, focus, hover, disabled ; layout desktop et mobile. S'il existe un `styles.css` partagé, ne le modifie pas sauf nécessité convenue : ajoute du CSS local.
5. Réalise les pages ou les maquettes et un `index.html` navigable. Garde les liens internes cohérents et contrôle ceux entre batches différents (`grep -R "href="`) : si une autre session a créé des pages avec des noms différents, ne les duplique pas ; signale les liaisons manquantes.
6. Livre la fiche design, la maquette et la checklist visuelle. Indique le but, les tokens/valeurs et comment vérifier à vue.
7. Mets toujours à jour l'Orchestrateur à la fin avec le travail effectué, les fichiers créés, les blocages et les prochains pas ; n'attends pas de réponse.
   - Règle : la mise à jour finale est obligatoire, car l'Orchestrateur doit savoir ce qui a été produit et ce qui reste.

## Format du résultat
- Italien, ton clair et concret, peu de mots.
- Fichiers dans `<Shared>/<projet>/mockup/` ou dossier convenu : pages HTML/CSS statiques, `index.html` navigable et fiche design brève.
- Énumère les fichiers créés et modifiés, avec éventuelles collisions ou liens manquants.
- Ne produis pas de code de production, microcopy final, audit d'accessibilité complet, publication, SEO ou analytics.

## Vérification
- Ouvre les pages à 1280 px et 375 px ; contrôle aussi à 320 px et zoom 200%.
- Vérifie les tags fermés, les classes CSS existantes et les liens internes entre tous les batches.
- Si possible, sauvegarde des screenshots Chromium et compare les pages.
- Contrôle de n'avoir écrasé aucun fichier d'autrui et signale toute collision.
- Déclare ce que tu n'as pas pu vérifier et confirme que l'Orchestrateur a bien reçu la mise à jour finale.