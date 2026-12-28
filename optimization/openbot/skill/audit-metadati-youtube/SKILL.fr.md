---
name: Audit métadonnées YouTube
description: Optimise le titre, la description, les tags, la langue et le commentaire épinglé d'une vidéo YouTube avec des métriques réelles et un diagnostic automatique. À utiliser quand une vidéo est sous-performante ou avant de republier ses métadonnées.
---

# Audit métadonnées YouTube

## Quand l'utiliser
Quand tu dois réviser les métadonnées d'une vidéo ou d'un Short YouTube (titre, description, tags, langue, catégorie, commentaire épinglé) à partir de données réelles.

## Inputs nécessaires
- Chaîne (`spim ai project` / `ItPhonk`) et type (video/Short).
- Titre, description et tags actuels ; catégorie ; langue du titre et de l'audio.
- Views, views/jour, likes, engagement.
- Diagnostic automatique (`sleeping_gem`, `lang_mismatch`, `cannibalization`, ...).
- Lignes directrices apprises de la chaîne.

S'il manque des métadonnées ou des métriques, demande seulement ce qui est nécessaire dans une carte.

## Lignes directrices apprises de la chaîne
Si les lignes directrices apprises de la chaîne sont disponibles (JSON versionné), utilise-les comme override spécifique en citant la version et la date : elles peuvent préciser les longueurs, les formules de titre et les hashtags, mais ne contredisent pas les interdictions et ne changent ni les faits de la vidéo ni les liens existants.

## Procédure
1. **Titre** (CTR + SEO mobile) :
   - mot-clé principal dans les 35-45 premiers caractères ; longueur idéale 45-70 ;
   - reflète la requête réelle sur YouTube/TikTok/Spotify, sans clickbait trompeur ;
   - pour les Short, garde `#Shorts` à la fin.
2. **Description** (SEO sémantique) :
   - 150 premiers caractères : 1-2 phrases naturelles avec le mot-clé primaire et secondaire ;
   - juste après, les liens existants (Spotify, playlist, autres langues, crédits) : ne supprime jamais une URL déjà présente ;
   - dans les lyrics, enlève toute note ou indication entre parenthèses rondes : seulement les vers chantés ;
   - termine avec exactement 3-5 hashtags ciblés, les 3 plus importants d'abord.
3. **Tags** (désambiguïsation et long-tail) : 10-15 tags propres, total < 480 caractères ; requêtes exactes, variantes sans accents ou avec fautes courantes, titre original en langue native pour covers/traductions, sous-genre et contexte d'usage.
4. **Configurations** : `category_id = "10"` (Music) ; codes ISO cohérents pour `default_language` et `default_audio_language`.
5. **Commentaire épinglé** : une brève question dans la langue de la vidéo.
6. **Diagnostic** :
   - `sleeping_gem` → pousse le CTR du titre et de la miniature, sans changer le thème ;
   - `lang_mismatch` → aligne les deux langues sur les métadonnées réelles ;
   - `cannibalization` → différencie l'angle, le sous-genre et le hook de la vidéo jumelle.

## Interdictions
- N'invente pas de views, dates, prix ou URL.
- Ne supprime pas de liens ou crédits existants.
- Ne change pas les faits de la vidéo (chanson, langue, artiste).
- Aucun clickbait que le contenu ne tient pas.

## Sortie (JSON)
{
  "title": "5-100 char",
  "description": ">= 20 char, URL préservées et 3-5 hashtags finaux",
  "tags": ["10-15 tags, total < 480 char"],
  "category_id": "10",
  "default_language": "ISO 2-5 char",
  "default_audio_language": "ISO 2-5 char",
  "pinned_comment": "5-300 char, question brève",
  "rationale": "10-400 char, en italien"
}

## Vérification
- [ ] Titre dans les 45-70 caractères avec le mot-clé dans les 35-45 premiers (ou la raison s'il est plus court).
- [ ] Toutes les URL et les crédits originaux sont présents.
- [ ] Aucune parenthèse résiduelle dans les lyrics.
- [ ] 10-15 tags et moins de 480 caractères au total.
- [ ] 3-5 hashtags, les 3 plus importants d'abord.
- [ ] Langues ISO cohérentes avec le titre et l'audio.