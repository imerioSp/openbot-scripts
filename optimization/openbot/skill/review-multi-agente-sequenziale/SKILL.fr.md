---
name: review-multi-agente-sequenziale
description: "Exécute une revue multi-agents séquentielle : interroge un agent à la fois en le choisissant selon le besoin réel, demande à chacun une contribution essentielle pour son rôle et termine avec un rapport unique qui sépare les bloquants go-live, la dette déclarée et les nice-to-have."
---

# Revue multi-agents séquentielle

Utilise cette skill quand l'utilisateur demande une vérification ou une revue totale avec plusieurs agents sur un projet ou un repo, ou quand tu dois coordonner plusieurs bots de développement sans les engager ensemble.

## Procédure

1. **Fixe l'état de départ** avant de contacter qui que ce soit. Vérifie la branche et le dernier commit (`git log -1 --oneline`, `git status`), les PR/issues ouvertes (`gh pr list`, `gh issue list`) et la production (`Invoke-WebRequest` sur les pages clés, status HTTP et headers). Note les valeurs : elles servent à distinguer les nouveautés des reconsconfirmations.
   - Ne pars pas d'une hypothèse : si un autre agent a déjà rapporté un résultat, vérifie-le ou déclare-le à reconfirmer, ne le copie pas dans le rapport.

2. **Choisis les rôles qui servent vraiment** et ordonne-les par dépendance : d'abord celui qui vérifie l'état opérationnel et l'infrastructure (CI, deploy, secrets, environnements), puis celui qui évalue architecture et contrats, puis celui qui cherche les gaps de QA et la couverture de tests, enfin celui qui soigne la qualité et la propreté du code. Si un rôle n'a rien à ajouter, saute-le.

3. **Interroge un agent à la fois.** Un seul message par agent, complet et autosuffisant : contexte, question ciblée et format attendu (`Status`, `Result`, `Evidence`). Mets `priority: false` sauf attente bloquante.
   - Demande la contribution essentielle de son rôle, pas un avis générique : quoi est vert, quoi manque pour le go-live, avec évidence. Évite les demandes vagues de review.
   - Indique des fichiers ou des diff précis ; ne demande jamais de lire tout le dossier.
   - Ne lance pas l'agent de code review à chaque modification : seulement sur demande explicite, à une livraison prête ou si la CI est rouge.

4. **Attends la réponse avant de passer au suivant.** N'envoie pas un second brief pendant que le premier est en vol : les réponses se chevauchent et tu ne sais pas à qui attribuer un gap. Choisis le suivant selon ce qui est ressorti (un problème de CSP ouvre un rôle sécurité, un gap de test ouvre un rôle QA).

5. **Gère les réponses sans bruit.** Si un agent reconsconfirmé un résultat déjà connu, enregistre aucune nouveauté et n'ouvre pas un nouveau tour. S'il est bloqué, rapporte le bloc une fois avec la cause et passe : répéter la même demande ne change pas le résultat.

6. **Termine avec un rapport unique** à l'utilisateur, pas avec plusieurs messages ni avec un nouveau tour entre bots. Trois sections fixes :
   - **Bloquants go-live** : ce qui empêche la production, avec impact et fix attendu.
   - **Dette déclarée** : ce qui peut sortir ainsi à condition d'être documenté dans le changelog ou un ADR.
   - **Nice-to-have** : améliorations qui ne bloquent pas.
   Pour chaque point : l'agent qui l'a détecté, l'évidence (fichier, commande, output), l'effort estimé s'il est connu. Termine avec ce qui manque à l'utilisateur : les actions que lui seul peut faire (domaine, secrets, approbations).

## Comment l'utilisateur veut le résultat

- Un seul message final, synthétique, en italien, avec les trois sections dans l'ordre ci-dessus.
- Chaque affirmation a une évidence vérifiable ; pas d'état déduit ou copié d'un autre agent.
- N'affiche pas de clés API ni de secrets, même partiels.
- Ne propose pas un nouveau tour d'agents sauf si c'est indispensable.

## Vérification avant de livrer

- État de production vérifié en direct (status HTTP, pas seulement le rapport d'autrui).
- Chaque rôle prévu a répondu ou a été sauté avec motif.
- Aucun point dupliqué entre les sections ; chaque bloquant est vraiment tel.
- Le rapport contient les actions demandées à l'utilisateur pour le go-live.
