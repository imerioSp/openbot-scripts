---
name: Integración de múltiples adjuntos
description: "Integra varios adjuntos (JSON, JSONL, CSV) en una base de datos o dataset en un solo turno, un archivo a la vez con checkpoints: valida, compara los duplicados, guarda los registros y reporta los conteos por archivo. Úsala cuando llegan varios archivos para unir o cuando un turno largo con muchos adjuntos puede fallar a mitad."
---

# Integración de múltiples adjuntos

## Resultado esperado

Todos los adjuntos válidos quedan integrados con cero duplicados, y un archivo roto o un turno interrumpido no pierde el trabajo ya hecho ni obliga al usuario a reenviar los archivos.

## Procedimiento

1. **Inventario.** Enumera cada adjunto con nombre, tamaño y número de registros esperado. Si un archivo no es legible o está truncado, señálalo y continúa con los demás.
2. **Un archivo a la vez.** Valida la estructura antes de tocar la base de datos: parsing exitoso, campos obligatorios presentes, tipos coherentes. Un archivo no válido se salta con el motivo, no bloquea a los otros.
3. **Clave de deduplicación.** Decide la clave antes de insertar (id externo, URL, nombre+ciudad, hash del registro) y compara cada registro tanto con la base de datos como con lo que ya has insertado en este turno.
4. **Checkpoint.** Tras cada archivo guardado en disco, guarda un pequeño estado: archivo procesado, registros insertados y saltados, timestamp. Si el turno muere, el retry parte de ahí sin duplicar.
5. **Inserción por lotes, una transacción por archivo.** Todo el archivo o nada: no dejes un archivo integrado a medias.
6. **Verificación final.** Cuenta los registros en la base antes y después y compara con el checkpoint. Reporta por cada archivo: leídos, válidos, insertados, duplicados saltados, errores.

## Restricciones

- Tras un error parcial, no pidas al usuario que reenvíe los archivos: retoma desde el checkpoint.
- No confíes en los conteos declarados: cuenta los registros reales.
- Un duplicado se salta, no se actualiza, si el usuario no ha pedido un merge.
- No pegues adjuntos enteros en el reporte: solo conteos y unos pocos ejemplos.
- Si un adjunto contiene datos personales, no los copies en el checkpoint ni en el reporte.

## Verificación

- Base de datos: registros totales = registros iniciales + insertados, y ningún duplicado sobre la clave.
- Para cada archivo existe un checkpoint marcado como completado, o el motivo del descarte.
- El reporte contiene los cinco conteos por archivo.