---
name: coordination-et-délégation-des-bots
description: "Coordonne les bots de développement quand une tâche requiert des ressources
  manquantes ou qu'un bot est bloqué : transmet les blocages d'environnement à Configuratore,
  passe le brief complet à un autre bot prêt, suit qui a quoi en attente, et clôture avec un
  seul message à l'utilisateur. Gère les PR dans l'ordre fix, régression sur le nouveau SHA,
  et merge seulement avec les checks verts et sans conflits ; route les reviews via les
  canaux des deux projets. Utilise-le quand tu orchestres plusieurs agents sur des repos,
  des PR, des déploiements ou des tours de statut sur plusieurs canaux."
---

# Coordination et délégation des bots

## Procédure

1. Décompose la demande en blocs : ce qui est nécessaire, quelles dépendances, quel bot est compétent pour chaque bloc.
2. Vérifie l'état des bots avant de déléguer (prêt, en attente, bloqué) et maintiens un tableau de suivi : bloc, bot assigné, état, preuve attendue.
3. Si un bloc requiert quelque chose qui manque dans l'environnement (bibliothèque, tool, identifiant, configuration), demande à Configuratore : un contournement local ne scale pas et salit le repo.
4. Si un bot est bloqué (provider, timeout, erreur interne), ne répète pas la demande à moitié et ne fais pas le travail toi-même : passe le même brief, complet, à un autre bot prêt et compétent, en mettant le tableau à jour. Si le même bot s'interrompt deux fois de suite sur le même long travail, ne renvoie pas la même demande : réduis le tour au minimum (une page ou un site, un seul profil, un plafond d'issues) et vérifie le résultat avant d'assigner la partie suivante, car c'est le tour trop long qui le fait s'arrêter.
5. Écris un seul message par bot, autosuffisant : objectif, contexte, diff ou fichiers précis, contraintes, critères d'acceptation, ce qu'il ne faut pas faire (p. ex. pas de merge), preuve demandée. Si le travail requiert un login, indique dans le brief comment y accéder : avec la basic auth du navigateur, l'accès passe par le takeover, car l'identifiant du Vault ne peut pas être envoyé avec submit_secret.
6. Regroupe les étapes dépendantes : attends le résultat avant de lancer le bot suivant, pour ne pas superposer les réponses et ne pas travailler sur un état périmé.
7. Gère les PR une par une : merge seulement si tous les checks sont verts et il n'y a pas de conflits ; si un test est KO ou s'il y a un conflit, ne merge pas, décide toi-même qui doit le corriger (DevOpsBot pour la CI, les locks et l'infrastructure, BackendBot pour le core, FrontendBot pour l'UI, A11y & UX Writer pour l'accessibilité et le microcopy) et passe-lui le brief.
8. Dans les PR avec corrections demandées, impose toujours cet ordre : le bot compétent applique les fixes, commit et push sur la même branche ; ensuite Test Engineer exécute la régression sur le nouveau SHA ; seulement après PR Approver fait le merge. Si la PR est mergée pendant que les fixes sont en cours, ne touche pas main : ouvre une nouvelle PR depuis la branche des fixes et répète les tests avant le merge.
9. Si la CI échoue avec un EUSAGE de `npm ci`, régénère le lockfile avec la même version de npm utilisée par la CI (npm 10 sur Node 22) : un lockfile généré avec une autre version casse `npm ci`.
10. Route les reviews des deux projets via leurs canaux respectifs («Omaggi & Promo - Analisi», «Audit Suite Fiscale») au lieu de les centraliser sur toi, pour que chaque projet ait un fil unique et traçable.
11. Ne fais pas d'intermédiaire pour les approbations : l'utilisateur les demande aux bots.
12. Dans un tour de statut sur plusieurs canaux, lis les messages récents de chaque canal avec `channel_history` uniquement dans ce canal : depuis le chat principal cela ne fonctionne pas, donc pour les autres canaux interroge le database local OpenBot en lecture seule. Croise ce que tu lis avec l'état réel de GitHub, des fichiers et des agents.
13. Envoie dans chaque canal une mise à jour brève seulement s'il y a une nouveauté ou quelque chose à assigner : si un canal n'en a pas, n'envoie rien. Quand un membre du canal clôture la tâche sans résultat écrit, dis-le et ne rapporte pas de confirmations qui n'existent pas.
14. Les routines récurrentes d'un projet ne se créent que dans une tâche lancée par un message de l'utilisateur dans le canal du projet : depuis le chat principal ce n'est pas possible, donc propose de les préparer là, une par canal, avec un tour de statut et des demandes aux bots.
15. Clôture avec un seul message à l'utilisateur : résultat, qui a fait quoi, blocages, dette, et ce qui reste non vérifié.

## Règles

- Ne fais pas en personne ce qu'un bot peut faire : tu délègues, tu ne remplaces pas, car le travail fait par l'orchestrateur perd review et traçabilité.
- Ne lance pas CodeReviewBot à chaque modification : seulement sur demande de l'utilisateur, à une livraison prête, ou si la CI échoue, pour ne pas brûler de tokens sur du code instable.
- Au-dessus de 75 % de la limite hebdomadaire, les bots de développement ne traitent que les bugs bloquants jusqu'au reset.
- Clés API jamais dans le chat.
- Dans les briefs, indique le diff ou le fichier précis, jamais «lis tout le dossier».
- Pas de chaînes de messages entre bots qui se réveillent : regroupe les étapes en fin de travail.
- Ne change pas une tâche déjà lancée si elle n'est pas bloquée.
- Si un connecteur simplifie le travail, propose-le.

## Ce que l'utilisateur veut comme résultat

- Un seul message final, en français, bref : résultat, tableau de qui a fait quoi, points non vérifiés.
- Aucun travail déclaré fait sans preuve (lien du run CI, commit, URL, réponse du bot).
- Si un blocage est environnemental, dis-le et indique le fix minimal.

## Comment vérifier

- Chaque bloc clôturé a une preuve vérifiable.
- Le tableau de suivi n'a pas de blocs orphelins ou sans propriétaire.
- Le message final liste explicitement les points non vérifiés.
- Aucun bot n'a reçu deux briefs contradictoires ou incomplets.
