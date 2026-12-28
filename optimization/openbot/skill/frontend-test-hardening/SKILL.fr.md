---
name: Frontend test hardening
description: "Renforce les tests frontend dans jsdom : sélecteurs par rôle et label
  accessible, timers fictifs pour les compte à rebours et les tests temporels, href
  indépendants du fuseau horaire et de la locale, DOM et init recréés pour chaque
  test, assertions sur l'état réel (aria-busy, aria-invalid, focus). Utilise-la quand
  tu écris ou corriges des tests UI jsdom fragiles ou flaky."
---

# Frontend test hardening (jsdom)

## Procédure

1. **Inspecte la suite existante.** Ouvre le fichier de test et classifie chaque test selon le type de fragilité : sélecteurs CSS, dépendance au temps, dépendance du fuseau/locale, état partagé, assertions sur les classes. Décide pour chacun s'il doit être réécrit.

2. **Remplace les sélecteurs fragiles.** Utilise d'abord `getByRole` avec le nom accessible, puis `getByLabelText` pour les champs, `getByText` pour le contenu ; ajoute `data-testid` uniquement lorsqu'aucun nom accessible stable n'existe.
   - Règle : ne pas utiliser de classes ni `nth-child`, elles cassent à chaque refonte du markup.

3. **Isole le temps.** Dans `beforeEach` : `vi.useFakeTimers()`. Pour les compte à rebours et les échéances : `vi.advanceTimersByTime(ms)` et vérifie la valeur attendue. Dans `afterEach` : `vi.useRealTimers()`.
   - Règle : sans la restauration dans `afterEach`, les tests suivants restent en attente ou échouent au hasard.

4. **Rends les href indépendants de la machine.** Construis l'attendu avec des chaînes littérales et vérifie les paramètres du lien un par un (date, titre, location avec des valeurs fixes).
   - Règle : ne pas générer l'attendu avec `new Date()` ou `toLocaleDateString()`, le résultat change selon le fuseau horaire et la locale.

5. **Recrée le DOM et l'init pour chaque test.** Dans `beforeEach` : remets `document.body.innerHTML` à zéro, réinitialise le module avec ses listeners, rétablis les mocks (`vi.clearAllMocks()` / `vi.restoreAllMocks()`).
   - Règle : sans réinitialiser les listeners et l'état de l'init, ils s'accumulent et les tests deviennent flaky.

6. **Vérifie l'état réel, pas les classes.** Vérifie `aria-busy`, `aria-invalid`, `disabled`, et où va le focus (`document.activeElement` sur le premier champ en erreur ou sur le récapitulatif). Pour le double envoi : simule deux soumissions et contrôle que la garde bloque la seconde (une seule requête vers le handler ou au fetch).
   - Règle : les classes CSS ne reflètent pas l'état accessible effectif.

7. **Aligne les commentaires sur le comportement.** Si un commentaire dans un fichier de production (ex. `js/calendar.js`) décrit avant/pendant l'init, vérifie ce que le code fait réellement et corrige uniquement le commentaire s'il est erroné.
   - Règle : ne pas changer la logique de production pour faire passer un test, sauf le minimum indispensable pour la rendre testable.

8. **Lance les vérifications.** `npm test`, puis les validateurs du projet (`validate-html`, `validate-ics` ou équivalents). Répète la suite avec des fuseaux différents, ex. `TZ=UTC npm test` et `TZ=Europe/Rome npm test`.
   - Règle : considère comme fait uniquement ce qui passe avec tous les fuseaux testés.

9. **Termine proprement.** Arrête les preview et processus lancés ; si tu as démarré des boucles ou des serveurs, sauve les PID dans un tableau (`pids+=($!)`) et tue-les, puis vérifie avec `pgrep -af "..."` qu'il ne reste rien. Ne fais ni merge ni déploiement.

## Ce que l'utilisateur attend comme résultat

- Tests verts et non flaky, indépendants de la machine, du fuseau et de la locale.
- Modifications de production minimales et uniquement pour la testabilité.
- Un seul message final avec : nouvelles modifications, nouveau SHA du commit, résultat des tests (et des validateurs).
- Aucun merge, aucun déploiement, aucune issue ouverte sans accord explicite.

## Comment vérifier

- `npm test` vert, avec le nombre de tests indiqué.
- Validateurs du projet verts.
- Même suite verte avec au moins deux `TZ` différents.
- `git log -1` affiche le SHA du commit sur la bonne branche.
- `pgrep` ne trouve aucun processus orphelin.
