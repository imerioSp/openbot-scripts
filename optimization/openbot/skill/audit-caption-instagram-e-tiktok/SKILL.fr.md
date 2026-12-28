---
name: Audit caption Instagram et TikTok
description: Vérifie et réécrit la caption d'un post Instagram ou TikTok sur le hook, la CTA, les hashtags et les mots-clés, sans changer la langue ni l'URL. À utiliser avant de publier ou de mettre à jour un post programmé.
---

# Audit caption Instagram et TikTok

## Quand l'utiliser
Quand tu dois relire la caption d'un post déjà programmé ou prêt, sur Instagram ou TikTok, et proposer une meilleure version pour la recherche et le CTR. Inutile pour les commentaires : ils ont la skill dédiée.

## Inputs nécessaires
- Plateforme (`instagram` ou `tiktok`) et artiste/chaîne.
- Caption actuelle.
- Problèmes signalés (s'il y en a).
- Lignes directrices de la chaîne/de la plateforme.
- Langue du morceau.

S'il manque la caption ou la plateforme, demande-les dans une seule carte.

## Lignes directrices apprises de la chaîne
Si les lignes directrices apprises de la chaîne sont disponibles (JSON versionné), utilise-les comme override spécifique en citant la version et la date : elles peuvent préciser hook, hashtags et formules, mais ne contredisent pas les interdictions et ne changent ni la langue ni l'URL.

## Procédure
1. Lis la caption et note : langue, hook actuel, CTA, hashtags, URL, notes de réalisation entre parenthèses ou en Markdown.
2. **Ne traduis pas** : garde la langue originale du post.
3. Réécris le hook dans les 90 premiers caractères (Instagram) ou 100 (TikTok), avec le mot-clé exact qu'un utilisateur chercherait.
4. Une seule CTA concrète : TikTok → commentaire ou sauvegarde ; Instagram → DM ou sauvegarde.
5. Termine avec 3-5 hashtags de niche, en bas.
6. Préserve chaque URL existante, identique et dans la position utile.
7. Supprime les parenthèses de réalisation AI et le Markdown (ex. `**`).

## Critères de qualité
| Critère | Instagram | TikTok |
|---|---|---|
| Hook (première partie visible) | < 90 caractères | < 100 caractères |
| Mot-clé exact dans le hook | obligatoire | obligatoire |
| CTA | DM ou sauvegarde | commentaire ou sauvegarde |
| Hashtags | 3-5 de niche | 3-5 de niche |

- Zéro hashtag génériques : `#fyp #foryou #viral #trending #reels #explorepage`.
- Pas de claims inventés (prix, dates, collaborations, chiffres).
- Si la caption est déjà correcte, renvoie-la inchangée et explique le pourquoi dans `rationale`.

## Sortie (JSON)
{
  "rationale": "10-220 char, en italien : ce qui change et pourquoi",
  "new_caption": "caption complète prête à coller",
  "hook_preview": "les premiers caractères de la nouvelle caption, dans la limite de la plateforme (5-100)",
  "target_keywords": ["3-6 mots-clés exacts"]
}

## Vérification
- [ ] `hook_preview` est identique au début de `new_caption` et respecte la limite de la plateforme.
- [ ] La langue n'a pas changé et toutes les URL sont présentes à l'identique.
- [ ] 3-5 hashtags de niche, aucun interdit.
- [ ] Une seule CTA, zéro Markdown et zéro parenthèse de réalisation.
- [ ] Aucune donnée inventée.