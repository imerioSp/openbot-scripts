---
name: Nettoyage des branches et des déploiements
description: "Effectue le nettoyage périodique des branches Git et des déploiements
  Vercel de plus de 7 jours : supprime uniquement ceux qui sont sûrs, liste ceux
  à décider et rapporte les suppressions et les sauts avec le motif. Utilise-le
  pour les nettoyages hebdomadaires approuvés ou quand il faut libérer des
  branches et des preview obsolètes."
---

# Nettoyage des branches Git et des déploiements Vercel

## Procédure

1. **Inventaire GitHub.** Liste les repos de l'utilisateur : exclue les forks, les archivés et sans push récent. Utilise le serveur MCP GitHub ; si un tool manque, utilise le connecteur GitHub de Composio déjà autorisé.
   - Ne contourne pas un tool manquant avec le shell : les suppressions doivent passer par un connecteur autorisé et tracé.

2. **Données par repo.** Pour chaque branche non-default, note : date du dernier commit, si elle est protégée, état de la PR liée (ouverte/fermée/fusionnée) et si le tip de la branche coïncide avec la head de la PR.
   - Si l'API ne renvoie pas la date, marque la branche comme « non datée » : ne devine pas et ne la supprime pas.

3. **Décision.** Supprime une branche uniquement si toutes les conditions sont vraies : dernier commit >7 jours, non protégée, non default, PR fusionnée dont le tip coïncide avec la head.
   - Jamais de suppression des branches default, protégées ou avec PR ouverte.
   - PR fusionnée mais avec des commits supplémentaires après la fusion (tip ≠ head) : ne supprime pas, signale.
   - Branches anciennes non fusionnées : liste-les seulement.

4. **Suppression.** Exécute les delete avec le tool disponible. Si le serveur MCP GitHub n'a pas le delete, utilise le connecteur GitHub de Composio. Si aucun des deux n'a le delete, arrête-toi et rapporte quel tool est nécessaire.
   - N'utilise pas le shell pour pallier, car cela contourne les permissions et la trace des actions.

5. **Vérification des branches.** Recompte les branches par repo avant et après ; confirme le nombre supprimé, les erreurs et que les branches default et protégées existent toujours.

6. **Vercel.** Liste les déploiements par projet. Ne jamais toucher : les déploiements de production, les déploiements liés à des domaines personnalisés, les 5 déploiements les plus récents par projet. Supprime uniquement les preview de plus de 7 jours.
   - Si le connecteur Vercel n'est pas connecté ou que le tool de delete manque, rapporte et saute : ne contourne pas.
   - Les déploiements anciens de production restent, même s'ils sont très anciens.

7. **Rapport.** Liste les suppressions par repo, les sauts avec motif (non fusionnées, PR ouverte, tip ≠ head, non datées, protégées) et les déploiements touchés. Termine par `✅ **Travail terminé**` ou `⏳ **Travail en cours**` avec le motif.

## Format du résultat

- Rapport bref en français, liste à puces : d'abord les suppressions, puis les sauts avec motif.
- Ne demande pas de confirmation pour ce que la routine a déjà approuvé ; demande uniquement pour les cas ambigus.
- Ne liste pas les branches ou déploiements intacts s'ils ne figurent pas comme « sauts avec motif ».

## Contrôles finaux

- Comptage des branches avant/après cohérent avec le nombre déclaré.
- Branches default et protégées toujours présentes.
- Aucun déploiement de production ou avec domaine personnalisé supprimé.
- Dernière ligne exactement `✅ **Travail terminé**` ou `⏳ **Travail en cours**` avec le motif.