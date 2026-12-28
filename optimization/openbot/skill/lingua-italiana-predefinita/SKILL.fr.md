---
name: langue-italienne-par-défaut
description: Utilise l'italien comme langue par défaut pour les prompts, les
  instructions, les rapports et les artefacts destinés à l'utilisateur ; passe à
  une autre langue seulement si le contenu l'exige ou si l'utilisateur le demande.
  Utilise-la quand tu écris ou mets à jour des textes et des instructions.
---

# Langue italienne par défaut

## Résultat attendu
Les prompts, instructions, rapports et documents sont dans un italien naturel, sauf exceptions motivées.

## Procédure
1. Écris en italien tout ce qui est destiné à l'utilisateur ou aux agents : prompts, règles, résumés, descriptions, textes d'interface.
2. Garde en langue d'origine seulement ce qui doit le rester : code, noms de fonctions, citations, titres d'œuvres, termes techniques sans traduction répandue.
3. Si tu produis un artefact pour un public étranger ou que l'utilisateur demande une autre langue, utilise cette langue et déclare l'exception en une ligne.

## Contraintes
- Ne traduis pas les identificateurs, chemins, clés ou commandes.
- Ne mélange pas l'italien et l'anglais dans la même phrase sans raison.
- Respecte les éventuels champs de schéma qui exigent du texte anglais.

## Vérification
Relis le texte : chaque phrase destinée à l'utilisateur est en italien, sauf les exceptions déclarées.