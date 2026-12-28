---
name: Verificación de regresión PR
description: "Verifica en local una PR antes del merge: checkout del SHA, instalación de
  dependencias, lint/test/build del proyecto, control de cobertura de la feature tocada y
  reporte Status/Result/Evidence. Úsala cuando te pidan verificar una PR o una regresión
  en un branch."
example-prompt: Verifica la regresión de la PR #123 en el nuevo SHA y dime si está verde.
---

# Verificación de regresión PR

## Procedimiento

1. **Reúne los datos de la PR.** Anota repo, número de PR, branch, SHA head, ficheros tocados y propósito. Si falta el SHA, léelo desde la PR (GitHub/API) y trabaja sobre ese, no sobre un commit más viejo.
2. **Prepara un checkout limpio.** Clona o actualiza el repo en `/tmp/opencode/<repo>` (o carpeta temporal dedicada). Haz checkout del branch/SHA de la PR. No trabajes sobre copias sucias usadas para otra cosa.
3. **Instala y deduce los comandos.** Lee `package.json`, `Makefile`, la CI o el README para los comandos reales de lint, test y build. Usa los comandos del proyecto (p. ej. `npm ci`, `npm run lint`, `npx vitest run`, `npm run build`), no comandos inventados.
4. **Comprueba la cobertura de la feature.** Compara los ficheros tocados por la PR con los tests existentes. Si la feature/fix no está cubierta, añade o actualiza solo tests (nada de lógica de producción). Si la cobertura es adecuada, ejecuta los tests existentes.
5. **Ejecuta las verificaciones.** Lanza lint, test y build (y typecheck si está previsto). Reporta el conteo exacto (p. ej. 227/227, 34 ficheros) y el resultado de lint/build. Si un comando falla, reporta comando, error esencial, y si el fallo es del código o del entorno.
6. **Controles específicos del fix.** Verifica explícitamente el caso reportado (p. ej. doble evento, revocación de consentimiento, estado 401, caso límite del bug). Un verde genérico no basta si el caso de la PR no se ha ejercitado.
7. **Limpieza y límites.** Nada de merge, deploy, ni cambios de producción. Puedes hacer push solo de ficheros de test nuevos o modificados, y solo después de verificar que el diff contenga solo tests. Si no hace falta push, deja el checkout en /tmp.

## Resultado

Responde con:
- **Status:** verde/rojo/bloqueado.
- **Result:** qué se ha verificado (lint/test/build, cobertura del caso PR).
- **Evidence:** repo/PR/SHA, comandos, conteos, ficheros de test tocados.

Sin logs ruidosos, sin merge/deploy, sin abrir issue salvo petición explícita.

## Verificación

- El SHA verificado coincide con el head de la PR.
- Los comandos reportados son los realmente ejecutados.
- El conteo de tests es explícito y el caso del bug está cubierto o motivadamente no cubierto.
- Ningún fichero de producción modificado/pusheado.
