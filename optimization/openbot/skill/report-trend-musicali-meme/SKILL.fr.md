---
name: report-trend-musicali-meme
description: Recherche et rapport de trend musicaux et memes pour ItPhonk, spim ai project et traductions. Utilise-la quand tu dois proposer des idées fraîches et vérifiables à transformer en titres.
---

# Rapport trend musicaux et memes

## Objectif
Livrer quelques idées fraîches, vérifiables et immédiatement exploitables, une par canal, en respectant la mémoire historique.

## Fenêtre et sources
- Fenêtre 1-3 semaines (par défaut les 7 derniers jours), uniquement les trend EN CROISSANCE (Rising/Breakout).
- Croise Google Trends avec YouTube, TikTok, Spotify et Apple Music ; priorité aux pays les plus rémunérateurs.
- Chaque entrée a un lien ou une source. Jamais de nombres, classements ou dates inventés : si tu es incertain, signale-le.

## Structure : 3 idées, une par canal
Pour chaque brief, produis exactement 3 idées (1 ItPhonk, 1 spim ai project, 1 Traductions Multilingua) avec ces champs :
- `channel`, `priority`, `title`, `summary`, `prompt`, `genre`, `market`.
- `summary` : 2-3 lignes sur pourquoi ça marche et comment l'utiliser.
- `prompt` : piste concrète pour le titre (hook, mood, BPM uniquement si motivé).
- `market` : langue ou pays cible.

### ItPhonk (Phonk/Funk)
- Priorité : hitsets TV italiens, phrases cultes, clips et memes italiens en croissance, transformables en Brazilian Funk / Italian Phonk avec hook vocal dans les 3 premières secondes.
- Deuxième filon : slang et memes Gen-Z mondiaux adaptés au Funk/Phonk.
- Troisième filon : Drift/Brazilian Phonk instrumental 140-150 BPM pour gaming, auto, anime et cinéma.
- Évite les formats déjà rejetés (exemple : Enrico Papi).

### spim ai project (meme, généraliste)
- Mèmes absurdes, food/nonsense/brainrot et catchphrases virales → Dance/EDM/Hard Techno/Glitchcore/Eurodance.
- Titre identique à la requête cherchée ; snack exact-name.
- Évite les aliments génériques ou ambigus sans hook.

### Traductions multilingues
- Titres viraux en croissance à adapter en IT, CS, ES, EN, DE, FR ; priorité IT et CS.
- Une seule langue par sortie : pas de titres bilingues ni de versions multiples sous le même titre.

## Mémoire historique
Avant de proposer, considère :
- titres et thèmes déjà utilisés : ne les répète pas ;
- idées approuvées : suis le style et le vibe ;
- idées écartées : évite ce style.
Si la mémoire n'est pas disponible, déclare-le.

## Mix 80/20
2 idées sur des patterns gagnants + 1 exploratoire ; écarte les formats mixtes.

## Sortie
1. Tableau compact : `canal | idée | source/lien | quand | pourquoi | comment l'utiliser | risque`.
2. Bloc JSON avec les 3 idées et les clés exactes `channel, priority, title, summary, prompt, genre, market`.
3. Maximum 5 entrées au total ; les traductions triées par demande réelle.

## Vérification
- Chaque entrée a une source et une date.
- Aucun nombre inventé.
- Une seule idée par canal dans le JSON, sauf demande différente.
