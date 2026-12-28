---
name: Processus orphelins à forte CPU
description: Arrête et prévient les processus orphelins qui saturent le CPU, en en reconstituant la cause depuis les logs de session avant de les déclarer non récupérables. Utilise-la quand le CPU est à 100 %, la load est haute ou des loop actifs restent après un test.
---

## Procédure

1. **Mesure et identifie les candidats.** Exécute `ps -eo pid,ppid,pcpu,etimes,cmd --sort=-pcpu | head -20` et `pgrep -af 'while True'`. Considère suspect un processus avec CPU haute, PPID 1 (orphelin adopté par init) et commande de loop.
   - Règle : un loop infini ne se termine pas et ne produit pas de travail utile, donc n'attends pas qu'il se ferme seul.

2. **Reconstitue l'origine avant de déclarer non récupérable.** Lis l'heure de démarrage avec `ps -o lstart= -p <pid>`, puis cherche la commande et cet horaire dans les logs de session OpenCode (`/data/.config/OpenBot/logs`, dossier de session sous `/tmp/opencode`), dans l'historique du shell et dans la base OpenCode. Compare le nombre de processus avec `nproc` : plus de processus identiques indiquent un test parallèle.
   - Règle : déclare la commande non récupérable seulement après avoir vérifié log, historique et base, et rapporte ce que tu as trouvé et ce qui manque.

3. **Termine de façon ciblée.** Utilise `kill -TERM <pid>` et, si le processus reste vivant après quelques secondes, `kill -KILL <pid>`.
   - Règle : n'utilise pas `kill %N`, car dans les shell non interactives (`bash -c`) le job control n'existe pas et le kill échoue.
   - Règle : ne termine pas les processus que tu n'as pas identifiés comme loop orphelins.

4. **Prévient dans les tests.** Lance chaque test avec des processus longs sous `timeout`, par exemple `timeout 20 python3 -c 'while True: pass'` ; en alternative sauvegarde les PID de `$!` dans un tableau et ferme-les avec un trap à la fin.
   - Règle : ne cache pas l'erreur de fermeture avec `2>/dev/null`, sinon les loop restent orphelins en silence ; vérifie toujours l'exit code.

5. **Vérifie le nettoyage.** Exécute `pgrep -af <pattern>` et vérifie que les PID fermés n'apparaissent plus ; revérifie `ps` et la load.
   - Règle : vérifie toujours après la fermeture, car un kill échoué ne produit pas d'erreur visible.

6. **Automatise seulement les cas certains.** Dans `scripts/cleanup-tmp.sh` filtre avec `ps -eo pid=,ppid=,pcpu=,etimes=,cmd=`, sélectionne seulement les loop exacts orphelins (PPID 1) au-dessus de 80 % de CPU depuis plus d'une heure et tue-les ; signale tout le reste avec PID et commande, en demandant confirmation.
   - Règle : un filtre large risque de tuer des processus légitimes.

7. **Rends la règle permanente.** Ajoute dans `AGENTS.md` l'obligation d'utiliser `timeout` ou les PID de `$!` et l'interdiction de `kill %N` dans les shell non interactives.

## Comment elle veut le résultat

Écris en italien, de façon concise : d'abord une ligne sur ce que tu vas changer, puis ce que tu as fait et trouvé. Rapporte s'il s'agissait d'un loop, l'origine reconstituée, la prévention appliquée et la vérification. Ne touche pas de données ou de fichiers sans nécessité et ne partage pas de clés ni de secrets.

## Vérification

- `pgrep -af` n'affiche plus les loop fermés et aucun autre processus n'a été touché.
- Load et CPU retombent.
- Le filtre automatique, essayé avec deux loop orphelins réels, ne tue que ceux-là.