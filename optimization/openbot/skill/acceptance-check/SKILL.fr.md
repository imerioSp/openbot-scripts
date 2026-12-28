---
name: "Acceptance Check"
description: "Teste une application web en production selon une checklist d'acceptation dans un vrai navigateur et renvoie PASS, FAIL ou BLOCKED avec des captures d'écran et des étapes de reproduction. À utiliser avant une release, après un déploiement, ou pour un smoke test planifié d'un site enregistré."
---

# Acceptance Check

## Quand l'utiliser

- Avant une release ou après un déploiement, pour décider si un changement peut être livré.
- Pour un smoke test récurrent d'une adresse de site enregistrée.
- Pas pour la revue de code ni le travail d'analyse de cause racine. Utilise Change Review ou Bug Triage pour ceux-là.

## Entrées

1. **Adresse du site.** De l'utilisateur, de la pull request, du message de déploiement, ou de la cible
   enregistrée.
2. **Checklist.** De l'utilisateur, de l'issue ou de la pull request (lis-la avec `gh` ou un plugin installé comme
   Linear), ou d'un document de périmètre. S'il n'y en a aucune, écris 3 à 8 éléments à partir du changement
   déclaré : le chemin principal d'abord, puis un cas limite, un état d'erreur et un élément qui ne doit pas
   avoir changé. Demande à l'utilisateur de confirmer la liste une fois avec `ask_user`.
3. **Compte de test.** Utilise le compte de test que l'utilisateur donne. N'utilise jamais un compte client
   réel. Si une étape nécessite un code de vérification, demande-le à l'utilisateur. Lis-le dans un onglet de
   boîte mail connecté uniquement si l'utilisateur l'a autorisé.

Pour une routine, lis la cible enregistrée depuis la table de données partagée `qa_targets` (adresse du site,
checklist, nom du compte de test, dernier résultat). Crée la table au premier enregistrement. N'y stocke jamais
de mots de passe.

## Étapes

1. Appelle `openbot_browser.list_tabs`. Ouvre un nouvel onglet pour le test. Ne réutilise pas un onglet avec une
   session réelle.
2. Charge l'adresse. Note l'adresse finale après redirections, le titre de la page et l'heure.
3. Pour chaque élément de la checklist, agis comme un utilisateur : clique, tape, soumet. N'appelle pas de
   scripts de page pour ignorer des étapes.
4. Après chaque élément, prends une capture d'écran qui montre le résultat. Nomme-la
   `<item number>-<short name>.png`.
5. Marque l'élément PASS, FAIL ou BLOCKED (voir la grille). Écris une ligne de preuve : le texte visible, la
   valeur, ou l'erreur affichée.
6. Pour chaque FAIL, écris des étapes de reproduction numérotées depuis un onglet neuf, le résultat attendu, le
   résultat réel, et toute erreur console ou requête échouée que le navigateur affiche. Réessaie l'élément une
   fois pour séparer un vrai échec d'un chargement lent. Signale un résultat qui change entre les essais comme
   FLAKY dans la ligne FAIL.
7. Calcule le verdict. Enregistre le résultat et l'heure dans `qa_targets` pour une cible enregistrée.

## Vérification de charge (uniquement si la checklist le demande)

Si la cible a un seul endpoint d'API et que la checklist inclut la latence ou le débit, lance un smoke k6 court
(0 à 10 utilisateurs virtuels, 30 secondes) contre lui, jamais contre du trafic de production que tu n'as pas la
permission de cibler. Signale la latence p95, le taux d'erreur et les requêtes par seconde à côté de l'élément,
avec le seuil de la checklist (par défaut p95 sous 500 ms).

## Grille

- **PASS:** l'élément a fait ce que dit la checklist, et la capture d'écran le montre.
- **FAIL:** l'élément s'est exécuté et le résultat est faux, manquant, ou affiche une erreur.
- **BLOCKED:** tu n'as pas pu exécuter l'élément : mur de connexion, code manquant, données manquantes, site
  hors ligne. Nomme le blocage.
- **Verdict:** FAIL si un élément a échoué. Sinon BLOCKED si un élément a été bloqué. Sinon PASS.
- Un élément que tu n'as pas exécuté n'est jamais PASS.

## Sortie

```
<VERDICT> — <site address> — <date and time>

| # | Item | Result | Evidence |
| 1 | Sign in with the test account | PASS | Dashboard shows "Welcome, Test" |
| 2 | Export CSV | FAIL | Button shows a spinner for 60 s, no file |

Failures
2. Export CSV
   Steps: 1. Sign in. 2. Open Reports. 3. Click Export.
   Expected: a CSV downloads.
   Actual: the spinner does not stop; console shows a 500 on the export request.

Not tested: <items and why>
```

Joins les captures d'écran avec `attach_files_to_response`.

## Approbations et conditions d'arrêt

- N'achète pas, n'envoie pas, ne supprime pas, n'invite pas de vraies personnes, et ne change pas de
  paramètres qui affectent d'autres utilisateurs. Si un élément de la checklist en exige un, marque-le BLOCKED
  et demande.
- N'ouvre pas d'issues, ne commente pas de pull requests, ne fusionne pas et ne déploie pas sans le oui de
  l'utilisateur.
- Arrête-toi et signale BLOCKED quand le site demande un moyen de paiement réel ou les données d'une vraie
  personne.

## Exécutions de routine

1. Lis `qa_targets`. S'il n'y a aucune cible et que tu n'as pas encore demandé, envoie un court message qui
   demande une adresse de site et une checklist, et enregistre que tu as demandé. Si tu as déjà demandé, appelle
   `routine_no_update`.
2. Exécute uniquement les éléments de smoke (les 3 à 5 premiers éléments).
3. Si tous les éléments passent et que le dernier résultat enregistré était aussi PASS, appelle
   `routine_no_update` et n'envoie rien.
4. Sinon, envoie la sortie ci-dessus. Un passage de FAIL à PASS vaut une courte ligne.

## Échecs courants

- Marquer un élément comme passé parce que la page s'est chargée. Le résultat de l'action doit être visible.
- Tester dans un onglet qui contient un compte réel connecté.
- Une seule capture d'écran longue pour toute l'exécution. Prends-en une par élément.
- Des étapes de reproduction qui commencent au milieu d'un flux. Commence depuis un onglet neuf.
- Signaler un chargement lent comme un bug sans réessai.