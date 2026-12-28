---
name: runbook-devops-deploy
description: "Runbook pour le deploy, la CI/CD, les secrets et le rollback d'une web app, incluant la connexion de domaines/DNS, la gestion des PR avec CI rouge, E2E en échec, conflits ou issues Jira/Linear ouvertes et le merge de PR approuvées, aussi en admin quand les checks sont rouges uniquement pour billing. Utilise-le quand tu dois livrer, configurer un pipeline, connecter un domaine ou restaurer un service."
---

# Runbook DevOps deploy

## Procédure
1. **Pre-flight** : repo/branch, CI verte, variables/secrets présents (jamais en clair), backup si besoin.
   - Si un job CI est rouge, lis le log du job avant d'hypothéser la cause : le fix doit partir de l'erreur réelle.
   - Si la cause est le lockfile, régénère `package-lock.json` avec la même major de npm utilisée par la CI (ex. npm 10 sur Node 22) et vérifie que `npm ci --dry-run` passe avec le npm de la CI et avec celui par défaut, avant de pusher : un lock créé avec une autre major peut passer en local et échouer en CI.
2. **Branch, PR et merge** : aligne la branche sur `main` ; si la PR est en conflit, merge `origin/main` dans la branche et fais un push normal, jamais de force push : tu conserves l'histoire partagée. Résous seulement le conflit, puis exécute `actionlint` et attends les contrôles verts avant de demander le merge.
   - Si la PR est `behind` et l'E2E est rouge, mets à jour la branche depuis `main`, reproduis le test en local et vérifie l'attente exacte des headers (ex. `noindex, nofollow`), puis corrige et rapporte le nouveau SHA avec les checks verts : une attente erronée fait échouer l'E2E même quand le code est correct.
   - Si un check CI est rouge seulement sur un step de gate voulu (ex. un gate pour un changement major de framework), ne faiblis pas l'audit : rends bloquant le step Audit (high) en retirant `continue-on-error` et retire le gate désormais redondant, avec la modification minimale au seul workflow et sans toucher au code applicatif. Committe sur la branche de la PR (jamais de force push) pour que le check repasse, vérifie le résultat et laisse le merge à celui qui a ouvert la PR.
   - **Merge** : avant de merger, vérifie qu'il n'y a pas d'issues Jira ou Linear ouvertes sur la PR : s'il y en a, ne merge pas et demande à l'Orchestrateur de diriger les fix. Après le fix, attends la régression sur le nouveau SHA et vérifie que la PR soit `MERGEABLE`. Avec l'ok explicite de Test Engineer et CodeReviewBot, merge la PR sans attendre un ok humain supplémentaire (sauf exception billing), mais seulement après rebase ou mise à jour de la branche depuis `main`, CI verte et vérification que le diff contient bien la modification décrite par le titre. Si le merge automatique échoue, utilise celui manuel. Si un check est rouge pour une raison réelle ou si le diff est incohérent par rapport au titre, ne merge pas et demande de refaire la PR.
   - **Exception billing** : si la PR est bloquée uniquement par des checks rouges pour billing de GitHub Actions (aucun échec réel de test/build/lint) et que l'utilisateur a donné un ok explicite au merge en admin, fais le merge admin : lis la protection de la branche `main` (ex. `gh api repos/{owner}/{repo}/branches/main/protection`), sauvegarde la valeur originale de `enforce_admins`, désactive-la si active, merge via l'API REST (ex. `gh api --method PUT repos/{owner}/{repo}/pulls/<n>/merge -f merge_method=<méthode>`) puis restaure la valeur originale en la revérifiant. `gh pr merge --admin` seul ne suffit pas avec `enforce_admins` actif, et le serveur MCP GitHub peut refuser le merge à cause du check rouge : l'API REST avec les permissions admin fonctionne.
3. **Domaine et DNS** (quand tu connectes un nouveau domaine) : crée d'abord la zone sur Cloudflare, puis fais configurer les nameserver par le registrar et attends l'état `active` avant de connecter le domaine au projet.
   - Juste après l'achat, le registre `.it` peut donner NXDOMAIN pendant quelques heures : revérifie NS/RDAP avant de bloquer le travail, car l'enregistrement peut ne pas encore être propagé.
   - Si le domaine n'est pas enregistré, rapporte ce qui est nécessaire à l'utilisateur sans l'acheter : l'achat est une décision de l'utilisateur.
4. **Deploy** : étapes exactes (build, migrations, release) ; un changement à la fois.
   - Si un fichier de données utilisé par le build (ex. `data/contests.json`) est dans le `.gitignore`, le build depuis GitHub ne le voit pas et le deploy publie en silence l'ancien snapshot : committe le fichier ou génère-le en CI et inclus-le dans l'artefact.
   - Ajoute une garde dans le workflow : en production elle échoue si l'export manque (en preview seulement un avertissement) et si le `count` n'est pas cohérent, pour ne pas publier une donnée périmée.
   - Avant de promouvoir, vérifie en local le build de production avec le fichier réel et le check des headers de production.
5. **Vérification** : healthcheck, logs, smoke test du flux critique.
6. **Rollback** : comment revenir à la version précédente, et quand le faire.
7. **Post** : note ce qui a changé et où.

## Sortie
- Checklist exécutée avec le résultat par étape.
- Commandes/actions répétables (sans secrets).

## Vérification
- CI verte avant le merge/deploy, sauf checks rouges uniquement pour billing avec merge admin et ok explicite de l'utilisateur.
- `npm ci --dry-run` ok avec le npm de la CI et avec celui par défaut quand le lockfile change.
- `actionlint` propre et contrôles verts après la résolution d'un conflit.
- E2E reproduit en local et headers attendus vérifiés avant de rapporter le nouveau SHA.
- Aucune issue Jira/Linear ouverte sur la PR avant le merge ; avec une issue ouverte le merge reste bloqué et le fix est dirigé vers l'Orchestrateur.
- Après un fix, régression verte sur le nouveau SHA et PR `MERGEABLE`.
- Si le merge automatique échoue, merge manuel exécuté et vérifié.
- Zone Cloudflare `active` et NS/RDAP cohérents avant de connecter le domaine.
- Build de production local avec le fichier de données réel et `check-headers` production OK avant de promouvoir.
- Garde du workflow vérifiée : export manquant échoue en production (avertissement en preview) et `count` incohérent est une erreur.
- Après un merge admin pour billing, `enforce_admins` est restauré à sa valeur originale et revérifié.
- Rollback défini avant de toucher à la production.
