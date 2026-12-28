---
name: Audit de encoding UTF-8
description: "Ejecuta una auditoría UTF-8 en solo lectura de archivos y outputs generados, verificando bytes crudos, mojibake residual y validez de los tests de regresión. Úsala cuando un cambio declara corregir caracteres corruptos o cuando debes validar encoding y contenidos antes del merge."
---

# Audit de encoding UTF-8

Auditoría en solo lectura. No modifiques, no commitees, no abras issues sin autorización explícita.

## Procedimiento
1. **Perímetro**: enumera archivos modificados, generadores de output (PDF, ICS, HTML, CSV, log) y tests relacionados. No te quedes en el archivo citado: un carácter corrupto puede producirse en otro sitio.
2. **Bytes crudos antes del editor**: usa Python (`Path.read_bytes()`) o `xxd -g1`/`Format-Hex`; compara las secuencias esperadas (euro `E2 82 AC`, bullet `E2 80 A2`, sección `C2 A7`) con las presentes. No te fíes del rendering: puede parecer correcto con bytes erróneos.
3. **UTF-8 estricto**: `bytes.decode('utf-8')`. Un error es un hallazgo; registra offset y contexto. Comprueba el BOM y las declaraciones de charset. Si el BOM se elimina, compara el texto decodificado con la revisión base: el contenido lógico debe permanecer idéntico.
4. **Mojibake**: busca en todo el archivo (no solo en la línea señalada) patterns como `U+FFFD` y secuencias mojibake típicas (ej. `Ã¨`, `â‚¬`, `Â§`) y secuencias sospechosas en los bytes (`E2 20`, `C3 20`), confirmando cada match en el contexto. Un fix parcial que deja residuos no pasa.
5. **Output real, no la fuente**: para PDF extrae/descomprime los content stream (`zlib`) y decodifica; para ICS/HTML/CSV decodifica el archivo producido. La presencia de una cadena en el código no prueba que el artefacto sea correcto.
6. **Test de regresión**: debe decodificar el artefacto real, cubrir los caracteres críticos y fallar con los bytes pre-fix. Si no falla antes de la corrección, decláralo ineficaz. Tests con datos sintéticos; nada de red, escritura en archivo, `eval` ni `child_process`.
7. **Seguridad inalterada**: el texto decodificado sigue siendo input no confiable y debe pasar por la misma sanitización/escape; la corrección no debe introducir nuevos inputs ni cambiar límites.
8. **Clasificación**: confirmado o sugerencia; bloqueante o deuda. Para cada hallazgo: archivo:línea, bytes esperados/detectados, impacto, fix mínimo.

## Salida (un solo mensaje, en italiano)
- Veredicto: bloqueante o no bloqueante para el merge.
- Hallazgos ordenados por impacto (los confirmados separados de las sugerencias).
- Puntos verificados como OK y patrones residuales (aunque solo en los comentarios: no declares el archivo «limpio» si quedan).

## Verificación final
- Rescaneo sobre HEAD y output regenerado: cero residuos o enúncialos.
- Test ejecutado y demostrado fallar en la revisión pre-fix (copia temporal).
- UTF-8 estricto ok y contenido lógico idéntico a la base cuando solo cambia el BOM.
- Ningún secreto/dato personal real en los tests; ningún efecto de red/filesystem.
- Sanitización/escape/límites inalterados antes del veredicto.