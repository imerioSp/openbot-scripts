---
name: Corrección del CI de una PR de Dependabot
description: Corrige el CI rojo de una PR de Dependabot (audit npm, conflictos con
  main, branch equivocado) trabajando siempre sobre el head branch de la PR, con
  fix mínimos, sin downgrade breaking y verificación local antes del push.
---

## Procedimiento

1. Inspecciona la PR antes de tocar nada: `gh pr view <n> --json headRefName,mergeable,mergeable_state,statusCheckRollup` y `gh pr diff <n>`. Trabaja solo sobre el head branch de la PR: un fix en un branch nuevo no actualiza la PR.
2. Ponte en el head branch con `gh pr checkout <n>`.
3. Identifica el step rojo (check o log del job). Si es el audit, reprodúcelo con `npm audit --audit-level=high`.
4. Antes de corregir un advisory, verifica si ya existe en main (`git fetch origin main`, luego audit en main). Si está, dilo explícitamente y corrige igualmente en el branch de la PR.
5. Para un advisory de dependencia transitiva, añade en `package.json` un `overrides` de la dependencia vulnerable a una versión parcheada del mismo major, luego regenera el lockfile con `npm install`. No aceptes el downgrade breaking propuesto por npm; si el override no es compatible, explica qué se rompe en vez de aplicarlo.
6. Si el branch está en conflicto (`mergeable_state` DIRTY), haz `git merge origin/main`: nunca rebase ni force push. Resuelve los conflictos privilegiando las versiones de main y regenera el lockfile con `npm install`.
7. Verifica en local en el branch antes del push: `npm ci`, `npm audit --audit-level=high`, lint, build, test.
8. Comprueba que el mensaje del commit describa de verdad el diff; si no, alinéalo.
9. Haz push en fast-forward al head branch (`git push origin HEAD:<head-branch>`), sin force, y deja correr el CI.

## Resultado esperado

- Un solo push fast-forward en el head branch de la PR, ningún force push, ningún branch paralelo.
- Fix mínimo y sostenible: override parcheado en vez de downgrade breaking.
- Respuesta final concisa en español: causa, fix aplicado, verificaciones locales, commit y branch, estado del CI, qué falta a quien debe mergear.
- Ningún deploy sin ok explícito.

## Cómo verificar

- `gh pr view <n> --json headRefName,mergeable,statusCheckRollup` muestra el head correcto, la PR mergeable y checks verdes.
- `npm audit --audit-level=high` sale limpio; `npm ci`, lint, build y test verdes en local.
