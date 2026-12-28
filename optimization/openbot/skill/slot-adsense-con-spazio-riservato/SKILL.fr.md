---
name: Emplacements AdSense avec espace réservé
description: Intègre des unités AdSense manuelles dans un site statique/Astro avec
  consentement, espace réservé anti-CLS et positions non intrusives. Utilise-la
  quand tu ajoutes ou déplaces des emplacements publicitaires, quand une annonce
  provoque un layout shift, ou quand tu dois vérifier ads.txt, CTA et consentement.
example-prompt: Ajoute les emplacements AdSense aux cartes d'offre et aux listes, sans annonce près du CTA et sans saut de page.
---

# Emplacements AdSense avec espace réservé

Objectif : insérer des annonces manuelles qui ne déplacent pas le layout, ne démarrent
pas avant le consentement et ne dérangent pas l'appel à l'action principal.

## Avant d'écrire du code

1. Récolne les ID `data-ad-slot` des unités (ils sont publics, ce ne sont pas des
   secrets) et les positions décidées. S'ils manquent, demande-les une seule fois à
   l'utilisateur.
2. Choisis des positions peu intrusives : jamais au-dessus de la ligne de flottaison,
   jamais adjacentes ou au-dessus du CTA primaire, jamais dans un bloc légal ou un
   formulaire.
3. Vérifie que `ads.txt` existe avec la ligne du publisher et que la CSP autorise les
   origines AdSense.

## Implémentation

- Crée un composant réutilisable qui ne rend que :
  `<ins class="adsbygoogle" data-ad-client=... data-ad-slot=... data-ad-format="auto" data-full-width-responsive="true">`.
  Ne répète pas le script AdSense dans chaque composant : charge-le une fois depuis le layout.
- Charge le script seulement après le consentement et remplis les emplacements avec
  `(adsbygoogle = window.adsbygoogle || []).push({})` une seule fois par `<ins>`
  (vérifie `data-adsbygoogle-status` avant le push).
- Cache les emplacements tant qu'il n'y a pas de consentement (ex. une classe sur `<html>`),
  pour ne pas laisser de boxes vides à ceux qui ont refusé. Si le consentement est
  révoqué, retire la balise et cache à nouveau les emplacements.
- Réserve l'espace avec du CSS (`min-height` réaliste pour le format, ex. 280px
  desktop et 250px mobile) pour éviter le layout shift (CLS).
- Dans les listes, insère l'annonce après N cards (ex. la sixième) ; si la liste est
  plus courte, après la dernière card, pour qu'elle ne finisse jamais à un endroit
  bizarre. Sur les pages très courtes, évalue l'espace en bas.

## Vérification

- `lint`, tests et `build` verts.
- Cherche les ID des emplacements dans la sortie générée pour confirmer qu'ils
  n'apparaissent que là où c'est prévu.
- Vérifie qu'aucune annonce n'est près du CTA et que le box réservé ne crée pas de
  sauts visibles.
- Rapporte les fichiers touchés et l'issue ; aucun deploy sans OK explicite.

## Limites

- Ne gère pas le consentement publicitaire, qui relève de la CMP de l'utilisateur.
- Avec Auto ads encore actif, les annonces peuvent apparaître hors des emplacements :
  signale de le limiter depuis le panneau AdSense.
