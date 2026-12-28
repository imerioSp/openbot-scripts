---
name: verifica-pr-di-dipendenze
description: Antes de decir que una PR de dependencias es mergeable, comprueba que
  título y diff sean coherentes, que el lockfile corresponda, que la versión nueva sea
  compatible con los paquetes que la usan, que no introduzca advisories conocidos y que
  los tests reales pasen. Úsala cuando apruebes o revises una actualización de paquete.
---

# Verificación de las PR de dependencias

## Resultado esperado
Un sí o un no motivado sobre la PR, basado en el diff real y en tests ejecutados, no en
el título.

## Procedimiento
1. Lee título, descripción y diff: el paquete y la versión declarados en el título deben ser los mismos que cambian en el diff y en el lockfile.
2. Busca actualizaciones no declaradas: otros paquetes, scripts, pins o ficheros generados tocados junto a la dependencia.
3. Verifica la compatibilidad con quien usa el paquete: comprueba las restricciones de los dependientes (`pip check`, `npm ls <pkg>`, `poetry show --tree` o equivalente), los peer range declarados (p. ej. `typescript-eslint` requiere `typescript <6.1.0`) y las notas de versión por breaking changes. Un peer range violado puede hacer desaparecer un plugin del lockfile en silencio: comprueba también qué se ELIMINA, no solo qué se añade.
4. Revisa los advisories conocidos para la versión vieja y la nueva (p. ej. OSV, `npm audit`, `pip-audit`): un bump que cierra una vulnerabilidad es un motivo más para aprobar; uno que introduce una es un bloqueo.
5. Ejecuta lo que el paquete toca: import, build, tests apuntados, y si es razonable la suite completa.
6. Si algo es incompatible, reporta la restricción exacta que bloquea (paquete, versión requerida, versión instalada) y la alternativa más pequeña.
7. Da el ok solo con dependencia coherente, restricciones satisfechas, ningún advisory nuevo y tests en verde; si no, no-ok con el motivo.

## Vincoli
- El título y la descripción de la PR no son pruebas: cuentan el diff, el lockfile y los tests.
- No actualices otros paquetes a escondidas para que la PR pase.
- Reporta lo que no has podido verificar.

## Verificación
El veredicto cita los tests ejecutados, el control de restricciones y el resultado de
advisories, o el bloqueo preciso encontrado.
