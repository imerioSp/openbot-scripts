---
name: commentaires-socials-ton-du-canal
description: "Écrit et publie les premiers commentaires sociaux dans le ton de la chaîne : brouillons liés au contenu, langue du morceau, un seul appel à l'action, approbation explicite avant publication."
---

# Commentaires sociaux dans le ton de la chaîne

## Procédure
1. **Récolte les posts** (Instagram via Composio, navigateur seulement si indispensable ; YouTube **uniquement avec les outils Composio, jamais avec le navigateur**). Pour chaque post, note l'URL, la chaîne, la langue apparente.
   - Pour YouTube, utilise les comptes Composio `youtube_amide-arauna` et `youtube_reap-fin` (alias `miPmS`).
   - Si Composio renvoie une erreur 403/quota épuisé sur YouTube, signale le blocage à l'utilisateur et ne bascule pas vers le navigateur : le quota est lié au projet Google API, donc relier OAuth ne le restaure pas.
   - N'ouvre pas le navigateur pour les commentaires YouTube : c'est la règle permanente de l'utilisateur et la section commentaires ne se charge pas depuis cette IP.
   - Si le connecteur ne couvre pas l'opération, n'improvise pas : vérifie s'il existe un connecteur adapté et propose de l'installer.
2. **Langue du morceau** d'après les métadonnées Drive indiquées. Morceau en anglais → commentaire en anglais ; sinon italien. Si les métadonnées manquent, déduis-la du texte/caption et indique-le dans le brouillon.
3. **Brouillon par post** : ton de la chaîne, référence concrète au contenu, un seul appel à l'action.
   - Pas de phrases génériques/promotionnelles (ex. « full song su Spotify »).
   - Un seul CTA par commentaire.
4. **Approbation** : montre le tableau `post | bozza` et obtient une approbation explicite avant de publier. Pour les décisions opérationnelles, demande à Orchestratore ; à l'utilisateur seulement les dépenses/paiements. Si la plateforme impose une confirmation, utilise la carte minimale. Sans approbation, ne publie pas.
   - Signale séparément ce que le connecteur ne peut pas régler (flag AI, audio de référence) au lieu de le promettre.
5. **Publie** avec le connecteur (commentaire immédiat) et confirme avec un seul message : ce qui a été publié, ce qui reste à faire à la main.

## Contraintes
- Ne publie ni n'envoie de pitch sans aperçu et approbation explicite.
- N'ouvre pas de tâches vers d'autres bots : délégations uniquement via Orchestratore.

## Vérification
- Chaque brouillon : un seul CTA, aucun texte promotionnel, langue cohérente avec le morceau.
- L'approbation explicite existe avant la publication.
- La règle YouTube de la procédure a été respectée : pas de navigateur, blocages 403/quota signalés à l'utilisateur.
- Le résumé final énumère les commentaires publiés et les opérations restées manuelles.
