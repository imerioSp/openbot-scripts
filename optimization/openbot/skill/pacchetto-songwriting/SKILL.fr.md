---
name: pacchetto-songwriting
description: Définit le pack de sortie d'un morceau (métadonnées, paroles, SEO social, cover art) et les lignes directrices par canal ItPhonk, spim ai project et traductions. Utilise-la quand tu prépares ou révises un morceau avant la production.
---

# Pack songwriting

## Quand l'utiliser
Avant de générer ou de réviser un morceau : fixe les champs de sortie, la ligne directrice du canal et le prompt de cover art. Elle ne remplace pas la production (Suno/Gemini), elle la complète.

## Règle de langue
- Notes de production, d'arrangement et prompt cover art : en anglais.
- Paroles et caption : dans la langue du marché cible.
- Si le marché n'est pas déclaré, demande-le dans une seule fiche avant d'écrire.

## Champs de sortie (tous obligatoires)
- `title` : titre court et viral.
- `bpm` : entier cohérent avec le genre.
- `key` : tonalité (ex. « F Minor »).
- `mood` : description courte.
- `music_specifications` : détails pour la génération audio (tempo, instruments, batterie, basse, synth, voix, progression, production).
- `lyrics_and_arrangement` : structure complète avec tags `[Intro] [Chorus] [Verse 1] [Pre-Chorus] [Verse 2] [Bridge] [Outro]`, cues de production en anglais et paroles dans la langue du marché.
- `youtube_titles` : exactement 3 titres à fort CTR, 45-65 caractères, meme/mot-clé exact dans les 35 premiers, rien de clickbait trompeur.
- `best_youtube_title_index` (0-2) et `youtube_title_rationale`.
- `hook_variants` : 3 variantes de hook, max 3 mots chacune.
- `youtube_description` : SEO, hook dans les 2 premières lignes, 3-5 hashtags ciblés en bas.
- `tiktok_caption` : query cherchable (titre + meme/genre + use-case) dans les 100 premiers caractères, CTA court, 3-5 hashtags de niche (pas de #fyp/#foryou/#viral).
- `instagram_caption` : première ligne sous 90 caractères, 2-3 lignes riches en mots-clés, CTA DM/partage, 3-5 hashtags ciblés.
- `threads_post` : conversationnel, max 320 caractères, question directe, max 1 hashtag.
- `hashtags` : 10 hashtags ciblés, sans `#`.
- `thumbnail_hook` : 2-3 mots EN MAJUSCULES à fort CTR.
- `cover_art_prompt` : prompt image anglais, détaillé (voir ci-dessous).

## Hook et viralité
- Hook rapide dans les 3-5 premières secondes : élément audio insolite, hook verbal ou drop bizarre.
- Contraste esthétique/sémantique : paroles ironiques sur une production épique.
- Sections memeables avec Break + Drop pour l'UGC.
- POV à la première personne, micro-expériences reconnaissables avec twist humoristique.

## Lignes directrices par canal
### ItPhonk
- Hook avec citation culte italienne dans les 3 premières secondes ; drop 132-145 BPM avec 808s distordus et voix hyper-énergique.
- Titre SEO uniquement italien : « Citazione Cult » + « Funk » ; pas de titres bilingues.
- Réplique les formats top ; évite les noms déjà refusés (exemple : Enrico Papi).
- Si la rétention 0-3s est faible, avance le drop et monte l'énergie vocale.

### spim ai project
- Trends snack/food globales exact-name, Eurodance 128-150 BPM ; titre 100% nom de produit viral.
- Hook et drop dans les 0-3 premières secondes : vocal hype ou crunch.
- Évite les aliments génériques ou ambigus sans hook.

### Traductions
- Release monolingue : une seule cible (IT, CS, ES, EN, DE, FR) ; titres bilingues ou versions multiples dans le même release interdits.
- Localise paroles et phonétique, pas le BPM ou la formule dance ; garde le hook original.
- Garde les refrains viraux et la métrique dans la langue d'arrivée.

## Cover art
Le `cover_art_prompt` doit décrire :
- sujet central iconique et hyper-reconnaissable, lisible aussi à 64x64 px ;
- cadrage 1:1 éditorial, faible profondeur de champ, fond propre ;
- rim lighting dramatique et séparation nette lumières/ombres ;
- palette dual-tone saturée avec un seul accent dominant ;
- contraintes techniques explicites : « no text inside the image », « no watermarks », « 3000x3000px resolution ».

Interdiction absolue de texte, lettres, chiffres, logos ou badges dans l'image.

## Exemples
Utilise peu d'exemples réels : 2 morceaux gagnants du catalogue (réplique l'énergie, la clarté et le format) et 1 anti-exemple (évite les défauts et le style écarté). Pas de listes longues.

## Vérification
- Tous les champs sont présents et non vides.
- 3 titres YouTube, 3 hooks, 10 hashtags ; longueurs respectées.
- Prompt de cover sans texte et avec 3000x3000px.
- Paroles dans la langue du marché, notes de production en anglais.