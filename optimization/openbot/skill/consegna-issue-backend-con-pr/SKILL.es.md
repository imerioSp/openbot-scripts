---
name: entrega-de-issue-backend-con-pr
description: "Gestiona la entrega de una issue backend end-to-end: implementa los
  fixes mínimos, añade tests dedicados, ejecuta la suite completa y bandit sobre los
  archivos tocados, abre la PR sin cerrar la issue, comenta el resultado y pide a PR
  Approver que evalúe y merge."
---

# Entrega de issue backend con PR

## Procedimiento
1. Parte del repo y de la issue: lee el brief y el código implicado, identifica el comportamiento esperado y los casos límite. Si el brief es ambiguo, pregunta solo lo mínimo indispensable.
2. Implementa el fix mínimo y dirigido, coherente con el estilo del repo. No amplíes el perímetro.
3. Añade tests dedicados para cada caso de la issue: happy path, errores, idempotencia, ausencia de jobs huérfanos o de dobles envíos cuando corresponda. Los tests deben fallar sin el fix.
4. Si los tests requieren una base de datos real, usa el PostgreSQL local: arranca el clúster, crea una base dedicada, usa solo datos falsos y luego detén el clúster al final del trabajo.
5. Ejecuta la suite completa, no solo los tests nuevos, y corrige las regresiones. Ejecuta `bandit` solo sobre los archivos tocados y atiende los hallazgos introducidos o residuales relevantes.
6. Verifica el diff: nada de archivos generados, secretos o cambios no relacionados.
7. Abre la PR hacia la rama principal con un título y un cuerpo que enlacen la issue, resuman el fix y listen los tests ejecutados. No cierres la issue.
8. Publica en la issue un comentario con el resultado: qué cambió, tests y bandit, enlace a la PR y estado de la PR. No pegues secretos.
9. Pide a PR Approver que evalúe y merge la PR; no esperes un ok explícito del usuario. Pasa las referencias de la PR y el contexto necesario.
10. Cuando PR Approver responde, reporta el resultado: aprobada y merged, o motivos de bloqueo y checks fallidos. Si se necesitan correcciones, actualiza la PR y repite los tests y bandit sobre los archivos tocados.

## Reglas y trampas
- Paso 2: no corrijas más de lo necesario, porque amplías el riesgo y la review.
- Paso 3: no te limites a los tests de la issue si tocas rutas compartidas, porque la suite completa puede revelar regresiones.
- Paso 4: no reutilices las bases de otros agentes, porque los datos se mezclan; no dejes el clúster encendido.
- Paso 5: no declares bandit limpio sin haberlo ejecutado sobre los archivos tocados, porque los hallazgos quedan ocultos.
- Paso 7: no cierres la issue con la PR, porque el cierre sigue el flujo acordado.
- Paso 9: no esperes aprobación humana si el proceso implica a PR Approver, porque bloqueas la entrega.

## Cómo debe ser el resultado
- PR pequeña y focalizada, con tests y descripción verificable.
- Issue actualizada con un comentario conciso y un enlace a la PR.
- Ningún merge hecho por ti: el merge lo hace PR Approver.
- Reporte final conciso: issue, PR, cambios, tests, bandit, resultado de la aprobación y del merge.

## Verificación
- Los tests nuevos cubren los casos de la issue y la suite completa está verde.
- `bandit` sobre los archivos tocados no muestra hallazgos residuales relevantes.
- La PR está abierta, enlazada a la issue, con los checks de CI iniciados o verdes, y la issue sin cerrar.
- El comentario en la issue contiene el resultado y el enlace a la PR.
- PR Approver ha dado resultado; si está bloqueada, se reportan motivos y próximos pasos.
