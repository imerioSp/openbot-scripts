---
name: Diagnostic du verrouillage de la base de données OpenCode
description: Diagnostique un tour OpenCode échoué avec une erreur de sauvegarde
  ou de verrouillage sur la base SQLite locale, en distinguant la concurrence en
  écriture d'une erreur de modèle. Utilise-la quand plusieurs agents en parallèle
  produisent des tours perdus, des blocages ou des fermetures anormales.
---

# Diagnostic du verrouillage de la base de données OpenCode

## Procédure

1. **Reconnais le symptôme** : tour non enregistré dans le stockage d'OpenCode ou message de base de données bloquée. Règle : traite-le comme une concurrence SQLite, pas comme une erreur de modèle, car le tour a été exécuté et seule l'écriture a échoué ; ne réessaie pas avec un autre modèle.
2. **Identifie la base** : `/data/.local/share/opencode/opencode.db`. Règle : ne touche pas `/data/.config/OpenBot/openbot.db`, qui contient les consommations des agents et doit être ouverte uniquement en lecture seule (`mode=ro`).
3. **Inspecte les logs et la taille** : vérifie la taille du fichier (`ls -lh`, `du -h`), cherche les occurrences de verrouillage dans le log d'OpenCode et compte-les par tranche horaire. Règle : corrèle les pics avec les routines ou les boucles en cours, car le verrouillage dure plus longtemps avec des tours longs et parallèles.
4. **Ne lance pas `opencode stats`** sur cette base : c'est lent et cela maintient le serveur occupé.
5. **Cartographie la concurrence** : agents actifs, routines en parallèle, serveurs MCP chargés par agent. Règle : chaque MCP ajoute des lignes écrites dans le `kv` à chaque tour.
6. **Réduis les écritures parallèles** par ordre d'impact :
   - déplace les routines lourdes sur des threads (`runIn: "thread"`) pour que chaque run reparte d'un contexte court ;
   - mets en pause ou supprime les boucles qui échouent en continu, surtout celles qui demandent une action humaine ;
   - coupe les MCP inutilisés par agent, en gardant seulement ceux utilisés par le travail ;
   - baisse le nombre d'agents exécutés en parallèle.
7. **Pour une base figée ou trop grande** : arrête le serveur OpenCode, exécute `VACUUM` (et un éventuel nettoyage du cache des schémas MCP), puis redémarre. Règle : fais-le serveur arrêté, sinon le verrouillage s'aggrave ; vérifie aussi l'espace libre sur le disque.
8. **Évalue les correctifs structurels** : retry avec backoff exponentiel sur les timeouts de verrouillage, sharding par session ou par arbre de sessions, mise à jour d'OpenCode. Règle : la version installée peut ne pas réessayer les verrouillages, donc vérifie la version et envisage la mise à jour.
9. **Si c'est le tour d'un autre agent qui est bloqué** : ne répète pas la même requête ; lis les étapes et les évidences déjà produites, complète le reste et ne demande que la partie manquante.
10. **Vérifie après les modifications** : recontrôle le log pour de nouvelles occurrences de verrouillage, compare les tours échoués et mesure les tokens par appel des agents lourds.

## Format du résultat

- Message bref en italien (dix lignes maximum) : cause (verrouillage SQLite), ce qui a déjà été appliqué, ce qu'il reste à faire.
- Tableau pour les agents anormaux : agent | tokens par appel | cause | action.
- Distingue toujours l'erreur de modèle de l'erreur de stockage et n'attribue pas les blocages aux prompts.
- Pour les dépenses, les envois, les accès ou les actions irréversibles, prépare la proposition et demande confirmation.

## Vérification

- Aucune nouvelle occurrence de verrouillage dans le log après les modifications.
- Moins de tours échoués et moins de tokens par appel sur les agents lourds.
- `opencode.db` stable en taille et `openbot.db` intact, jamais modifié.
