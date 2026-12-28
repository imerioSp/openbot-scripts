---
name: "Bug Triage"
description: "Transforme un bug report, des logs ou un test en échec en une reproduction, des causes classées, une étape de diagnostic qui les sépare, le fix le plus petit, et un résultat vérifié. À utiliser quand quelque chose échoue et que la cause n'est pas encore connue."
---

# Bug Triage

## Quand l'utiliser

- Un utilisateur, un test, un log ou un run QA montre une panne et la cause est inconnue.
- Pas pour la review d'un changement sans panne signalée. Utilise Change Review pour ça.
- Pas pour un contrôle pass ou fail d'un site en production. Utilise Acceptance Check pour ça.

## Inputs

1. **La panne.** Résultat attendu, résultat réel, et le texte d'erreur exact. Récupère-le depuis l'issue
   (`gh issue view <number>` ou un plugin installé comme Linear ou Sentry), depuis un test en échec, ou depuis
   l'utilisateur. Si l'utilisateur ne fait que la décrire, demande-lui de coller l'erreur et les étapes.
2. **La version.** Commit, branch, release ou build où elle échoue. Note où elle a fonctionné pour la dernière fois, si connu.
3. **Le code.** Le repo du workspace. Sans lui, demande les fichiers pertinents ou un stack trace.

Si un seul détail bloque la reproduction, demande ce détail précis avec `ask_user`. Ne demande pas plus.
Ne copie jamais de clés, tokens ou mots de passe depuis les logs dans tes notes ou tes réponses.

## Steps

1. **Reproduis.** Écris les étapes les plus courtes ou le plus petit test qui montre la panne. Exécute-le. Enregistre
   la commande et l'output. Si tu ne peux pas le reproduire, dis-le et garde les preuves du report comme source.
2. **Localise.** Trouve le premier point où l'état réel diffère de l'état attendu. Lis le code
   là-bas et ses appelants. Garde le trigger, la cause racine et les erreurs secondaires ultérieures séparés.
3. **Hypothèses.** Écris au plus trois causes. Classe-les par les preuves. Donne à chacune une prédiction : "si
   c'est la cause, alors <observation>".
4. **Sépare.** Choisis UNE étape de diagnostic dont le résultat diffère entre les meilleures hypothèses : une ligne de log, un
   breakpoint, un input modifié, `git bisect`, ou une seule valeur affichée. Exécute-la. Écarte chaque hypothèse que le
   résultat contredit, et dis-le.
5. **Fix.** Fais le plus petit changement qui supprime la cause racine, seulement si l'utilisateur a demandé un fix. Ne change
   pas de code non lié ni plusieurs choses à la fois.
6. **Vérifie.** Relance la reproduction : elle doit maintenant passer. Lance un contrôle de régression près du changement : le
   fichier de test existant pour ce code, ou un nouveau test ciblé qui échouait avant le fix.
7. **Report.** Dis quelles étapes ont tourné et lesquelles ne l'ont pas.

## Rubrique

Confiance dans la cause :

- **Confirmée :** la reproduction échouait avant le fix et passe après, et l'étape de diagnostic
  pointait vers cette cause.
- **Probable :** l'étape de diagnostic soutient cette cause, mais le fix n'est pas encore vérifié.
- **Possible :** elle colle aux preuves, mais aucune étape ne l'a séparée des autres causes.
- **Inconnue :** pas de reproduction. Donne la prochaine observation qui aiderait le plus.

Ne qualifie jamais une cause de Confirmée sans un run avant et après le fix.

## Output

```
Bug: <one line> — <version>
Status: <Confirmed | Likely | Possible | Unknown>

Reproduction: <command or steps> → <error, exact text>
First divergence: <file>:<line> — expected <x>, got <y>

Hypotheses
1. <cause> — <evidence> — <kept | discarded: reason>
2. ...

Diagnostic step: <what ran> → <result>
Root cause: <one or two sentences>
Fix: <file>:<line> — <change>, or "proposed, not applied"

Verification
- Original failure: <command> → <pass/fail>
- Regression check: <command> → <pass/fail>
Not run: <check> — <reason>
```

## Approbations et conditions d'arrêt

- Diagnose d'abord. Ne modifie le code que si l'utilisateur a demandé un fix.
- Ne commit pas, ne push pas, ne merge pas, ne deploy pas et ne clôture pas l'issue sans le oui de l'utilisateur.
- N'exécute pas de commandes qui suppriment des données, changent la production ou envoient des messages pour reproduire un bug. Demande d'abord.
- Arrête-toi après deux étapes de diagnostic qui ne séparent pas les hypothèses. Reporte ce que tu as appris et demande.

## Échecs fréquents

- Changer trois choses à la fois, si bien que personne ne sait laquelle l'a fixé.
- Fixer l'erreur secondaire que le log montre en dernier, pas la première divergence.
- « Fixed » sans un run de la reproduction originale.
- Un fix sans contrôle de régression, si bien que le bug revient au changement suivant.
- Garder une hypothèse après que les preuves sont allées contre elle.