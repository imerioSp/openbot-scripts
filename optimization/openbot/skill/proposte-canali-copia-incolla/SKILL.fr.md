---
name: propositions de canaux copier-coller
description: Présente des instructions ou modifications pour les canaux sous forme de blocs de texte prêts à copier et coller dans le chat, un par canal, sans étapes intermédiaires ni demande de confirmation. À utiliser à chaque fois que vous proposez des titres, des instructions ou des membres de canaux à l'utilisateur.
---

## Procédure

1. **Préparez toutes les propositions en un seul tour.** Avant de répondre, terminez l'élaboration complète (texte, titres, membres) : les propositions doivent être définitives, pas des brouillons.
2. **Format : un bloc de texte par canal.** Pour chaque canal, un bloc de code `text` encadré par des sections `##` avec le nom du canal (et id/id court si connu), prêt à copier et coller dans le chat. Un seul message avec tous les canaux.
3. **Structure interne de chaque instruction** (remplacement complet) : `But :`, puis sections `État`/`Pipeline` (si nécessaire), `Rôles` (un par ligne, «Nom : tâche »), `Contraintes (dépenses 0€ sans ok explicite, déploiement/merge uniquement avec ok et CI verte, secrets), `Résultat` (livrable, état, prochaine action).
4. **Titres :** si change le titre, proposez-le dans le bloc ou à côté de la section du canal, comme texte prêt, pas comme explication.
5. **Aucun étape intermédiaire :** ne demandez «procedo?» ni ne présentez d'options A/B/C pour le format ; livrer les blocs d'ores et déjà est l'action.
6. **Aucune confirmation ni remerciement :** après que l'utilisateur ait collé, appliquez les modifications et ne riport que le résultat (ce qui a été appliqué, vérifié).
7. **Évitez les références méta :** à l'intérieur des blocs, rien sur la façon dont les instructions ont été écrites ou des références à des conversations précédentes ; les blocs doivent être autonomes et lisibles par quiconque les colle dans le canal.

## Pièges courants

- Ne regroupez jamais plus d'un canal dans un seul bloc : si ils sont jointes, le collage ira dans le mauvais canal.
- Ne marquez pas les blocs comme « proposition » ou « à confirmer » : l'utilisateur colle directement ; un texte ambigu crée un tour supplémentaire.
- Ne publiez pas les blocs si manque même un canal demandé : le tour doit couvrir toutes les modifications en une seule fois, sinon il faut des tours de complétion.
- Si une limite de plateforme bloque l'application (ex. file d'attente ou limite de messages), signalez-le en une ligne après les blocs, sans interrompre la livraison.

## Résultat attendu

Un seul message avec : section `##` pour chaque canal, un bloc `text` copiable pour chacun, toutes les modifications (instructions, titres, membres) couvertes. Vérification finale : chaque bloc est autonome, substitution complète, sans secrets ni données personnelles, et le compte des canaux correspond à la demande.