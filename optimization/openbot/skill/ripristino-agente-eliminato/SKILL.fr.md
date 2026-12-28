---
name: ripristino-agente-eliminato
description: Recrée un agent supprimé par erreur avec le même profil, modèle et accès, récupère les routines et les skills et déclare ce qui n'est pas récupérable. Utilise-la quand un agent a été effacé et doit être restauré sans réactiver des routines incompatibles.
---

# Restauration d'agent supprimé

## Procédure
1. **Identifie l'agent supprimé.** Utilise l'id fourni par l'utilisateur ; s'il manque, cherche dans le log d'événements par nom et propriétaire. Si les résultats sont ambigus, pose une seule question de clarification. Règle : ne déclare pas récupérables chat, fichiers ou mémoire, car la suppression est définitive.
2. **Récrée l'agent.** Copie le profil, la description, le modèle/provider et les accès/connecteurs de l'ancien agent. Vérifie la configuration du nouvel agent avant de continuer. Règle : ne change ni le modèle ni les permissions, sinon ce n'est pas une restauration équivalente.
3. **Récupère les routines depuis le log d'événements de la base de données.** Filtre les événements sur l'ancien id et reconstruis les routines. Règle : n'invente pas les routines absentes ; si le log ne les contient pas, déclare-le.
4. **Réassigne les skills.** La bibliothèque partagée reste intacte : réassigne celles connues ; si la liste exacte n'est pas récupérable, attribue les plus adaptées au rôle et dis-le. Règle : ne présente pas la sélection comme la liste originale.
5. **Récrée les routines en pause et vérifie la compatibilité.** Avant de les activer, vérifie le système d'exploitation, le shell et les chemins par rapport à l'hôte. Règle : n'active pas une routine écrite pour un autre système (p. ex. PowerShell et chemins Windows sur serveur Linux), car elle échouerait ou pourrait déplacer/supprimer des données erronées ; propose de l'adapter ou laisse-la en pause.
6. **Effectue un contrôle léger.** Attribue au nouvel agent une tâche brève en lecture seule pour confirmer l'environnement et le modèle. Règle : aucune modification pendant le premier contrôle.
7. **Rapporte à l'utilisateur en un seul message.** Énumère les routines recréées, les skills réassignées, ce qui est perdu et les choix ouverts (adapter ou laisser en pause). Règle : pas de clés ni de valeurs secrètes dans le résumé.

## À quoi le résultat doit ressembler
Concis, en italien, orienté vers les actions : ce qui a été restauré, ce qui n'est pas récupérable, ce que l'utilisateur doit décider. Ne promets pas une restauration complète si ce ne l'est pas.

## Vérification
- L'agent existe avec un profil, un modèle et des accès équivalents.
- Les routines récupérées sont présentes, en pause et déjà vérifiées pour OS/shell.
- Les skills partagées sont assignées.
- L'utilisateur a reçu un résumé unique avec les pertes déclarées et les prochains choix.
