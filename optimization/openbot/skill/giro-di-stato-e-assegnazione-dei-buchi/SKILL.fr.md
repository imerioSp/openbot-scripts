---
name: Tour d'état et attribution des trous
description: "Effectue un tour d'état sur un projet ou un canal : collecte l'état depuis toutes les sources en lecture seule, dédoublonne, n'attribue que les vrais trous avec un message complet par bot, met à jour le document d'état seulement si quelque chose change et ne rapporte que les nouveautés ; s'il n'y a rien de nouveau, n'envoie aucun message. Utilise-le pour des tours d'état récurrents (quotidiens ou à la demande) sur n'importe quel projet."
---

# Tour d'état et attribution des trous

Procédure générique pour un tour d'état récurrent : comprendre où en est le travail, ce qui manque et qui le prend, sans dupliquer ce qui est déjà couvert.

## Quand l'utiliser

- Routine ou workflow d'état quotidien sur un projet ou un canal.
- Demande explicite de « statut du projet » ou « qui a quoi ».
- Après un audit qui a détecté des points ouverts sans propriétaire.

## Étapes

1. **Collecte l'état (lecture seule).** Lis les sources utiles du projet : document d'état, historique du canal, tracker (issue/ticket), PR du repo. N'ouvre pas la même source deux fois ; pour les sources longues, utilise une extraction ciblée (une page à la fois, pas de re-fetch). N'écris rien à cette phase.
2. **Énumère les points ouverts.** Pour chaque point : description brève, propriétaire (s'il y en a un), état (ouvert, en cours, en attente, bloqué). Aucune inférence non vérifiée : si une donnée manque, je la signale comme donnée manquante.
3. **Dédoublonne.** Écarte un point si :
   - il a déjà un propriétaire et aucun blocage qui exige une nouvelle attribution ;
   - il est déjà couvert par un message récent dans le canal ou par un tour précédent ;
   - il est déjà enregistré dans le document d'état avec un état à jour.
    Le critère est « évite les messages répétés », pas « supprime le travail ».
4. **N'attribue que les vrais trous.** Pour chaque trou, un seul message au bon bot pour le domaine de compétence (utilise `openbot.list_agents` / le contexte du canal pour le choix, jamais un nom au hasard). Le message se tient debout seul : objectif, contexte nécessaire, ce qui a déjà été essayé, ce qu'il ne faut PAS faire, à quoi ressemble le résultat fini. Priorités fausses sauf attentes, pas de chaînes, pas de confirmations ni de remerciements.
5. **Mets à jour le document d'état** avec une ligne datée seulement si le tour change quelque chose (nouveau attributaire, état changé, nouveau trou). Si rien ne change, ne le touche pas.
6. **Récapitulatif bref.** Un seul récapitulatif synthétique : seulement les nouveautés et seulement ce qui attend l'utilisateur/décision humaine. S'il n'y a rien de nouveau : aucun message, aucun récapitulatif, silence. « Aucune activité » est un résultat valide : n'invente pas de problèmes par besoin d'exhaustivité.

## Contraintes

- Jamais de dépenses, d'envois à des personnes externes ou d'actions irréversibles : les décisions opérationnelles sont prises par l'agent qui fait le tour ; seules les dépenses et les paiements restent à l'utilisateur.
- Pas de secrets dans le message ou dans les notes ; pas de modification du repo non demandée ; pas de création d'agents.
- Chaque message d'attribution est autonome : le destinataire ne voit ni ton chat ni la mémoire.
- Ne réattribue pas un travail déjà commencé s'il n'est pas bloqué.

## Vérification du succès

- Chaque trou a au maximum un attributaire et un message ; aucun bot n'a reçu le même point deux fois dans une journée.
- Le document d'état (s'il est mis à jour) a une ligne datée cohérente avec les attributions faites.
- Le récapitulatif (s'il est présent) ne contient que des nouveautés ; si le tour est vide, rien n'a été envoyé.
