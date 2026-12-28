---
name: Attenuation des locks SQLite OpenCode
description: Atténue les erreurs « database is locked » d'OpenCode en limitant la concurrence des tours au lieu de modifier le binaire. Utilise-la quand le log montre des locks SQLite récurrents avec plusieurs agents en parallèle.
---

# Atténuation des locks SQLite OpenCode

## Procédure

1. **Mesure avant d'agir.** Compte les erreurs `database is locked` dans le log (`/data/.local/share/opencode/log/opencode.log`) et vérifie l'espace disque avec `df -h /data` : si le disque est presque plein, libère de l'espace avant tout le reste, car un disque plein génère des locks même avec peu de concurrence.
2. **Vérifie le busy_timeout.** Cherche dans le runtime avec `grep "OPENCODE_DB_BUSY_TIMEOUT_MS" app.asar` (ou dans le chemin équivalent de l'installation).
3. **Ne patche pas le binaire** si le timeout est une constante compilée (100 ms) : le patch se perd à chaque mise à jour et ce n'est pas une solution durable.
4. **Fais une sauvegarde** de la configuration avant de la modifier : copie `/data/.config/OpenBot/openbot-host-turn-limits-v1.json` dans un fichier `.bak`.
5. **Limite la concurrence** dans le JSON, en gardant `limitPolicy` sur `wait` ainsi les requêtes excédentaires restent en file au lieu d'échouer :
   ```json
   {"version":1,"turnLimit":6,"agentTaskLimit":2}
   ```
   `turnLimit` coupe les pics de tours simultanés ; `agentTaskLimit` empêche un seul agent de monopoliser les slots. Si le nombre d'agents ou la charge change, adapte les valeurs en gardant un rapport d'environ 3:1 entre la limite du serveur et la limite par agent.
   Valide le fichier avant de l'appliquer avec `jq . <file> > /dev/null` : un JSON cassé empêche le démarrage.
6. **Vérifie qu'OpenBot est actif** et qu'il a lu la nouvelle configuration (processus en cours, JSON valide).
7. **Recompte les erreurs** dans le log après la modification et compare-les au compte initial. Une fenêtre d'observation courte ne suffit : revérifie après au moins 24 heures avant de déclarer le problème résolu.

## Règles

- Ne modifie pas le binaire pour changer le timeout : la modification ne survit pas aux mises à jour.
- N'édite pas la configuration sans sauvegarde.
- Préfère réduire la concurrence plutôt que toucher la base de données.
- Le redémarrage/mise à jour automatique quand OpenBot est inactif (`scripts/watch-idle-update.sh`) est une intervention séparée : vérifie-la seulement si demandée, ne la confonds pas avec l'atténuation des locks.
- Si les erreurs continuent après l'atténuation, revérifie le disque et le nombre d'agents en parallèle avant d'abaisser encore les limites.

## Résultat attendu

Un report bref en italien : configuration appliquée (valeurs de `turnLimit` et `agentTaskLimit`), compte d'erreurs avant et après, état des processus, et l'avertissement que la vérification doit être répétée dans les 24 heures suivantes. Si le timeout n'est pas modifiable, dis-le explicitement au lieu de tenter un patch.