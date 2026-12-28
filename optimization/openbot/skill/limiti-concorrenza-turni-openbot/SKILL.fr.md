---
name: Limites de concurrence des tours OpenBot
description: "Atténue les erreurs «database is locked» d'OpenBot en réduisant les
  tours parallèles dans openbot-host-turn-limits-v1.json, avec backup et
  vérification. Utilise-la quand plusieurs agents tournent ensemble et que les logs
  montrent des locks ou des tours perdus : busy_timeout n'est pas modifiable, la
  limite de concurrence est la solution."
---

## Procédure

1. **Mesure le symptôme.** Cherche «database is locked» dans les logs de l'hôte et compte les agents actifs en parallèle : ils te servent à justifier la valeur choisie et à la comparaison après la modification.
2. **Vérifie d'abord l'espace disque.** S'il est presque épuisé, signale-le aussitôt : cela aggrave les locks et peut être la cause réelle.
3. **Ne patche pas le runtime pour augmenter busy_timeout.** C'est une constante fixe (100 ms dans le runtime OpenCode), sans variable ni réglage, donc la modification se perd à chaque mise à jour. Ne touche pas au binaire.
4. **Demande l'ok avant de modifier l'installation** et explique en une ligne ce que tu feras. Sans ok, arrête-toi au diagnostic.
5. **Lis la configuration.** Ouvre `openbot-host-turn-limits-v1.json` dans la configuration de l'hôte OpenBot et note les valeurs actuelles des tours parallèles (globaux et par agent).
6. **Fais aussitôt un backup :** `cp openbot-host-turn-limits-v1.json openbot-host-turn-limits-v1.json.bak`. Il sert à restaurer si le service ne démarre plus.
7. **Règle les limites :** au maximum 6 tours en parallèle sur le serveur et 2 par agent. Motif : avec beaucoup d'agents simultanés les pics génèrent des centaines de locks ; 6 les coupe sans arrêter les routines, qui au maximum attendent en file. Si le nombre d'agents ou la charge change, adapte les valeurs en gardant un rapport d'environ 3:1 entre la limite serveur et la limite par agent.
8. **Valide le fichier avant de l'appliquer :** `jq . openbot-host-turn-limits-v1.json > /dev/null`. Un JSON cassé empêche le démarrage.
9. **Redémarre ou recharge OpenBot** si la configuration se lit au démarrage, puis vérifie que les processus sont actifs avec `pgrep`/`ps`.
10. **Contrôle les logs après la modification :** aucune nouvelle erreur «database is locked» ne doit apparaître.
11. **Recontrôle après 24 heures.** Si les locks reviennent, propose un patch du runtime ou une mise à jour upstream avec retry sur le lock ; ne monte pas busy_timeout à la main.
12. **Redémarrage automatique quand inactif (si demandé à part) :** vérifie `scripts/watch-idle-update.sh` ; il doit attendre deux contrôles consécutifs à zéro tour, mettre à jour via HomeCloud et s'éteindre après 24 heures ou s'il n'y a rien à installer. C'est une intervention séparée des limites de concurrence : ne les confonds pas.

## Forme voulue pour le résultat

Réponds en italien, brièvement. Pour chaque point indique l'état (fait ou bloqué) et ce dont l'utilisateur a besoin. Si tu as modifié un fichier, écris le nom, les valeurs avant → après et où se trouve le backup. Si une intervention exige des paiements ou est irréversible, arrête-toi et demande. Ne colle aucune clé, token ni secret dans la réponse.

## Vérification

- `jq . openbot-host-turn-limits-v1.json` se termine sans erreur.
- Les processus OpenBot sont actifs.
- Aucun nouveau «database is locked» dans les logs juste après la modification et après 24 heures.
- Le backup est présent et restaurable.
- Si demandé, le watcher d'inactivité est actif et confirmé dans le log.