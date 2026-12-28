---
name: Audit des workflows OpenBot
description: "Exécute l'audit des workflows OpenBot : inventorie les workflows actifs,
  identifie les longues chaînes, les gardes non propagées, les canaux de output
  désormais inactifs et les actions irréversibles sans approbation, et propose des
  divisions, fusions, suppressions ou nouvelles routines. À utiliser quand tu dois
  vérifier et optimiser les workflows OpenBot, aussi comme audit périodique."
---

# Audit des workflows OpenBot

## Avant de commencer
- Énumère les workflows actifs en lisant pour chacun titre, description, instructions, steps, trigger et output.
- Pour chaque workflow, récupère les runs récentes et leur résultat.
- Vérifie que chaque canal de output existe encore actif : un canal archivé fait échouer le run même si le travail a réussi.
- Récupère les guidelines OpenBot à jour (repo GitHub, Discord, doc officielle). Cite seulement ce que tu as vérifié ; si une source n'est pas joignable, déclare-le et n'invente pas.

## Inventaire
- Construis un tableau : workflow, fréquence, steps agent (séquentiels/parallèles), output, dernier run, jugement.
- Calcule où se concentre le coût : peu de workflows avec beaucoup de steps valent plus que des retouches de titres.
- Marque les workflows sans runs enregistrés : tu ne sais pas s'ils fonctionnent, déclare-le au lieu de le supposer.

## Analyse de chaque workflow
1. Compte les steps en série. Divise les longues chaînes : un step en échec arrête tous les nœuds en aval et il n'y a pas de retry automatique.
2. Vérifie la propagation des gardes "no work". Chaque step ne voit que l'output du step précédent, donc la garde ne se propage pas toute seule : mets une branche conditionnelle juste après le pre-check qui ferme le flux avec un message court quand il n'y a pas de travail.
3. Contrôle les outils utilisés. `routine_no_update` et `routine_report_failure` valent seulement dans les routines : dans un workflow, utilise `[[no-update]]` pour te taire et écris le résultat dans le report.
4. Identifie les actions irréversibles (merge, suppressions, deploy). Mets un nœud d'approbation avant chacune et uniformise la policy : si un workflow demande une approbation et un autre non, aligne.
5. Cherche les contextes figés qui vieillissent (numéros de référence, états passés). Remplace-les par la lecture de l'état actuel.
6. Cherche les redondances : zones doubles entre workflows, issues dupliquées par des steps parallèles. Fusionne ou réduis les zones et fais clôturer ou unir les doublons au step de synthèse.
7. Contrôle les conflits d'horaire : espace les runs proches et déplace les anchor si deux travaux partent à quelques minutes d'écart.
8. Évalue les nouveaux workflows ou routines seulement s'ils couvrent un vrai trou ; pas de routines de contrôle supplémentaires.
9. Relis titre, description, instructions et steps : clarifie les titres vagues ou ambigus ; réduis les instructions répétées ou contradictoires sans réécrire ce qui fonctionne.

## Décisions
- Divise si la chaîne est longue et les steps sont indépendants.
- Fusionne si deux workflows font le même travail ou se chevauchent.
- Supprime seulement si le travail est déjà couvert et aucun output ne dépend de ce workflow ; en cas de doute, demande.
- Applique les améliorations sans attendre confirmation, sauf dépenses, envois à des personnes, accès ou actions irréversibles : pour celles-ci, demande confirmation avec les mots exacts de l'utilisateur.
- Une routine ne peut pas modifier les workflows : si la demande vient d'une routine ou si les modifications doivent être appliquées par quelqu'un d'autre, ne les applique pas toi-même.

## Sortie
- S'il n'y a rien de nouveau ni de pertinent, n'envoie aucun message.
- Si tu as appliqué les modifications : un seul message avec la synthèse en haut, le tableau de l'inventaire, les problèmes qui comptent, les modifications appliquées. Décris chaque modification avec un effet mesurable (steps économisés, tokens, runs plus robustes), pas avec des jugements génériques. Déclare ce que tu n'as pas vérifié (ex. une branche conditionnelle pas encore exécutée) et quand tu le verras. Termine avec la prochaine échéance utile (prochain run ou prochain audit) sans promettre des tests que tu n'as pas faits.
- Si les modifications doivent être appliquées par quelqu'un d'autre : le résultat est seulement le message prêt à coller pour cette personne. Pour chaque modification, indique quoi changer, où (workflow/nœud/routine), quoi garder identique et demande une confirmation au travail fait (nom de l'élément et révision/statut mis à jour). Inclus pour chaque modification l'effet mesurable attendu. N'ajoute pas d'autre texte hors du message.

## Vérification finale
- Relis chaque workflow modifié : trigger, ordre des steps, output, gardes.
- Confirme que les canaux de output sont actifs et que les approbations précèdent les actions irréversibles.
- Confirme qu'il ne reste ni outils de routine ni nombres figés.
- Si tu as envoyé le report complet, confirme qu'il inclut la prochaine échéance utile et les limites de la vérification.