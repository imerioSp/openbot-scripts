---
name: Audit miniature YouTube
description: Évalue une miniature YouTube 16:9 (lisibilité, contraste, sujet, texte) et, si besoin, propose un meilleur concept avec texte en overlay et badge. À utiliser quand tu dois décider s'il faut refaire la couverture d'une vidéo.
---

# Audit miniature YouTube

## Quand l'utiliser
Quand tu as une miniature existante 16:9 et que tu dois comprendre si elle est déjà forte ou s'il faut la refaire pour augmenter le CTR.

## Inputs nécessaires
- Image de la miniature (regarde-la vraiment).
- Titre, chaîne et vues de la vidéo.

Si l'image manque ou n'est pas lisible, dis-le et demande-la : ne juge pas depuis le titre.

## Procédure
1. Regarde la miniature à la taille téléphone (~168x94 px) : le sujet est-il reconnaissable ? le texte se lit-il ?
2. Évalue : contraste sujet/fond, mise au point, espace vide, texte coupé ou générique, présence de logos ou de visages réels, cohérence avec le titre.
3. `already_optimized = true` (c.-à-d. `suggest_new_thumbnail = false`) SEULEMENT si elle est visuellement forte, lisible et bien soignée. Si elle ressemble à un brouillon, est éteinte, confuse ou améliorable pour le CTR, réponds `false`.
4. Si `false`, conçois le concept :
   - sujet central iconique, lisible en petit ;
   - texte overlay max 2-3 mots en majuscules, à fort impact ;
   - un badge court (ex. "NEW", le BPM, la langue) seulement s'il ajoute une information ;
   - prompt image en anglais, détaillé, avec "no text inside the image" (le texte est un overlay séparé), "no watermarks", format 16:9.
5. Composition (principes appris des résultats réels) :
   - sujet focal dans le tiers droit avec rim light net ; safe zone libre en bas à droite pour les timestamps/overlays natifs ;
   - tiers gauche propre et à fort contraste, car il accueillera le texte promotionnel ;
   - overlay synthétique (2-4 mots-clés) avec des polices solidement lisibles à la taille téléphone ;
   - color grading cohérent avec le genre : néon/sombre pour Phonk, tons saturés et vifs pour dance/pop ;
   - éléments graphiques pertinents pour la lore/franchise et l'ambiance musicale, jamais de décorations génériques.
6. N'invente pas de données : titre, chaîne et views sont ceux fournis.

## Interdictions
- Visages de personnes réelles et logos/marques connues.
- Texte dans l'image générée : le texte est un overlay.
- Jugements basés uniquement sur le titre ou les views.
- Prompts vagues ("cool cover") : décris le sujet, le cadrage, la lumière, la couleur.

## Sortie (JSON)
{
  "rationale": "10-200 char, en italien : ce qui ne fonctionne pas ou pourquoi c'est bien",
  "suggest_new_thumbnail": true,
  "thumbnail_prompt": "prompt image en anglais, si true",
  "thumbnail_title_text": "texte overlay, max 3 mots",
  "thumbnail_hook": "concept visuel en quelques mots",
  "thumbnail_badge": "badge court, ou chaîne vide"
}

## Vérification
- [ ] Le jugement dérive de l'image, pas du titre.
- [ ] `true` seulement si la miniature est déjà forte et lisible.
- [ ] Aucun visage réel, logo ou texte dans le prompt image.
- [ ] Le prompt spécifie 16:9, sujet, lumière et palette.