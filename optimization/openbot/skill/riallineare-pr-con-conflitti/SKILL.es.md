---
name: Riallineare PR con conflitti
description: "Realinea una pull request en conflicto con main: merge de main en la rama, resolución de código, documentación y lockfile, regeneración de la baseline PDF y reverificación completa antes de repushear. Úsala cuando una PR tiene mergeable_state dirty, los checks no arrancan por conflictos o la rama se quedó atrás."
---

# Realinear PR con conflictos

## Objetivo

Llevar una PR en conflicto a un estado mergeable: rama alineada a `main`, conflictos resueltos sin perder trabajo, checks verdes en el head actualizado.

## Workflow

1. **Estado real antes de tocar nada**
   - Lee la PR (número, head, base, `mergeable_state`) y los checks requeridos.
   - `git fetch origin` y comprueba cuántos commits va por detrás: `git log --oneline HEAD..origin/main`.
   - Si la rama ya está detrás de main pero sin conflictos, haz primero el update branch desde UI/API y salta a la verificación.

2. **Prepara un clon limpio**
   - Trabaja sobre un clon del repo, no sobre las carpetas del workspace.
   - `git checkout <branch>` y `git merge origin/main` (no rebase en ramas compartidas ya abiertas en PR, salvo petición explícita: el rebase requiere force push).

3. **Resuelve un conflicto a la vez**
   - Código: entiende la intención de ambas partes (`git log`/blame en los bloques) y conserva la semántica, no solo la sintaxis. Si main renombró algo, converge al nombre de main y actualiza los call site.
   - Documentación y texto: conserva ambas adiciones si no se contradicen.
   - Lockfile y generados: no los resuelvas a mano. Regenera con el package manager del repo y verifica que el diff toque solo el lockfile.
   - Si un archivo es binario o generado (baseline PDF, snapshot): regénéralo con el script del repo, no hagas merge del binario.

4. **Reverificación completa**
   - Lint, typecheck, unit, build locales.
   - Tests de integración/E2E que el repo requiere.
   - Regenera la baseline PDF/snapshot si existe un script dedicado y comprueba el diff: debe contener solo las modificaciones esperadas.
   - Repite los checks que ejecuta la CI obligatoria, para que la PR no vuelva a roja.

5. **Push y espera**
   - Push normal (`git push`), sin force push si no está autorizado.
   - Espera los nuevos checks en el head actualizado: los checks obligatorios valen sobre el merge commit actualizado, no sobre el viejo.
   - Actualiza la PR/el responsable con: PR, conflictos resueltos, archivos tocados, resultado de los checks.

## Reglas

- Nunca force push, nunca merge ni cierre de la PR sin ok explícito del titular.
- Si el conflicto es sobre lógica que no conoces, para, reporta los archivos y pregunta al responsable del código: mejor un bloqueo claro que una resolución inventada.
- Reporta: número de PR, resultado, sha, motivo del bloqueo si sigue bloqueada.

## Verificación de éxito

La PR está `mergeable`, los checks obligatorios están verdes en el último head y el diff respecto a main contiene solo el trabajo intencionado.
