---
name: Gate fix, test, merge
description: "Impón el orden fix, test, review, merge sobre una pull request:
  ningún merge mientras la regresión sobre el nuevo commit no esté verde y la review
  positiva no esté publicada en la PR. Úsala cuando coordines review, fix, test y
  merge de una PR, o cuando una PR ha sido mergeada demasiado pronto."
---

# Gate fix, test, merge

Objetivo: una PR llega a merge solo después de que los fix estén dentro, la regresión corra sobre el commit definitivo y la review positiva esté publicada en la PR.

## El gate

1. **Fix**: todas las correcciones pedidas están pusheadas. Enumera los commits de fix y quién los hizo.
2. **Test**: la CI y la regresión corren sobre el SHA del último commit del branch. Un run verde sobre un commit viejo no vale.
3. **Review**: la review positiva está publicada en la PR en GitHub, no solo reportada en chat.
4. **Merge**: solo si el run verde es sobre ese SHA, la review está en la PR y `mergeable_state` es `clean`. Si alguien ha pusheado después, el gate se reabre.
5. Después del merge: verifica que main esté verde sobre el commit de merge.

## Procedimiento

1. Abre la PR y anota el SHA head (`git rev-parse HEAD` o la página de la PR).
2. Compara el SHA con el del último run de CI verde. Si no coinciden, espera o relanza.
3. Si aún hay fix en curso, bloquea el merge y dilo claramente: «merge en espera de los fix en <X>».
4. Asigna cada test rojo al responsable correcto, con el error y el archivo.
5. Antes de pedir el merge, revisa la PR: si la review positiva existe solo en chat, no pidas la aprobación y hazla publicar en GitHub, porque PR Approver no puede desbloquear lo que no ve en la PR.
6. Si la cuenta MCP coincide con el autor de la PR, GitHub bloquea la auto-aprobación: publica la review como `COMMENT` y deja el `APPROVE` formal a PR Approver; si ninguna aprobación es registrable, usa el bypass admin previsto por el ruleset (decisión A2) sin detener el gate, siempre que no haya reviews negativas.
7. Pide el merge squash solo con la CI verde y `mergeable_state=clean`; un estado no limpio indica conflictos o bloqueos, así que párate y reporta el motivo.
8. Si la PR ya ha sido mergeada demasiado pronto: no la reabras, abre una PR de follow-up con el fix y cita la anterior.
9. Realine el branch con main antes del último run, no después.

## Reglas

- Nunca «merge y ya lo arreglo»: el merge no es un paso de avance.
- No declares verde sin un run que muestre el SHA correcto.
- Si el equipo está en conflicto sobre el merge, decide el titular del proyecto, no tú.
- Si CodeQL está rojo en un test que verifica una URL, compara `urllib.parse.urlparse(url).hostname` en vez de `"host" in url`, porque el substring match se dispara como alerta high de sanitización.

## Verificación

- El run verde muestra el SHA mergeado.
- La review positiva es visible en la PR en GitHub.
- `mergeable_state` es `clean` antes del merge.
- main queda verde después del merge.
- Reporte: PR, SHA, estado de fix, test, review y merge, responsable de cada bloqueo.
