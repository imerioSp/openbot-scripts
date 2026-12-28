---
name: "Bug Triage"
description: "Convierte un bug report, logs o un test fallido en una reproducción, causas ordenadas, un paso de diagnóstico que las separa, el fix más pequeño, y un resultado verificado. Úsalo cuando algo falla y la causa aún no se conoce."
---

# Bug Triage

## Cuándo usarlo

- Un usuario, un test, un log o un run de QA muestra un fallo y la causa no se conoce.
- No para una review de un cambio sin fallo reportado. Usa Change Review para eso.
- No para un check pass or fail de un sitio en vivo. Usa Acceptance Check para eso.

## Inputs

1. **El fallo.** Resultado esperado, resultado real, y el texto de error exacto. Obténlo del issue
   (`gh issue view <number>` o un plugin instalado como Linear o Sentry), de un test fallido, o del
   usuario. Si el usuario solo lo describe, pídele que pegue el error y los pasos.
2. **La versión.** Commit, branch, release o build donde falla. Nota dónde funcionó por última vez, si se sabe.
3. **El código.** El repo del workspace. Sin él, pide los archivos relevantes o un stack trace.

Si un solo detalle bloquea la reproducción, pide ese detalle con `ask_user`. No pidas más.
Nunca copies claves, tokens ni contraseñas desde los logs a tus notas o respuestas.

## Steps

1. **Reproduce.** Escribe los pasos más cortos o el test más pequeño que muestre el fallo. Ejecútalo. Registra
   el comando y el output. Si no puedes reproducirlo, dilo y mantén la evidencia del report como fuente.
2. **Localiza.** Encuentra el primer punto donde el estado real difiere del estado esperado. Lee el código
   allí y sus llamantes. Mantén separados el trigger, la causa raíz y los errores secundarios posteriores.
3. **Hipótesis.** Escribe como máximo tres causas. Ordénalas por la evidencia. Da a cada una una predicción: "si
   esta es la causa, entonces <observación>".
4. **Separa.** Elige UN paso de diagnóstico cuyo resultado difiera entre las mejores hipótesis: una línea de log, un
   breakpoint, un input cambiado, `git bisect`, o un solo valor impreso. Ejecútalo. Descarta cada hipótesis que el
   resultado contradice, y dilo.
5. **Fix.** Haz el cambio más pequeño que elimine la causa raíz, solo cuando el usuario pidió un fix. No cambies
   código no relacionado ni varias cosas a la vez.
6. **Verifica.** Ejecuta la reproducción de nuevo: ahora debe pasar. Ejecuta un check de regresión cerca del cambio: el
   archivo de test existente para ese código, o un test nuevo enfocado que fallaba antes del fix.
7. **Reporta.** Di qué steps corrieron y cuáles no.

## Rúbrica

Confianza en la causa:

- **Confirmada:** la reproducción falló antes del fix y pasa después, y el paso de diagnóstico
   apuntó a esta causa.
- **Probable:** el paso de diagnóstico apoya esta causa, pero el fix aún no está verificado.
- **Posible:** encaja con la evidencia, pero ningún paso la separó de las otras causas.
- **Desconocida:** sin reproducción. Da la próxima observación que más ayudaría.

Nunca llames a una causa Confirmada sin un run antes y después del fix.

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

## Aprobaciones y condiciones de parada

- Diagnostica primero. Edita código solo cuando el usuario pidió un fix.
- No commitees, no hagas push, no mergees, no deployes ni cierres el issue sin el sí del usuario.
- No ejecutes comandos que borren datos, cambien producción o envíen mensajes para reproducir un bug. Pregunta primero.
- Para tras dos pasos de diagnóstico que no separan las hipótesis. Reporta lo que aprendiste y pregunta.

## Fallos comunes

- Cambiar tres cosas a la vez, así nadie sabe cuál lo arregló.
- Arreglar el error secundario que el log muestra al final, no la primera divergencia.
- «Fixed» sin un run de la reproducción original.
- Un fix sin check de regresión, así el bug vuelve en el siguiente cambio.
- Mantener una hipótesis después de que la evidencia fue en su contra.