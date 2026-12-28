---
name: lengua-italiana-predeterminada
description: Usa el italiano como lengua predeterminada para prompts, instrucciones,
  informes y artefactos destinados al usuario; pasa a otra lengua solo si el
  contenido lo exige o el usuario la pide. Úsala cuando escribas o actualices
  textos e instrucciones.
---

# Lengua italiana predeterminada

## Resultado esperado
Los prompts, las instrucciones, los informes y los documentos están en italiano natural, salvo excepciones motivadas.

## Procedimiento
1. Escribe en italiano todo lo destinado al usuario o a los agentes: prompts, reglas, resúmenes, descripciones, textos de interfaz.
2. Mantén en lengua original solo lo que debe permanecer así: código, nombres de funciones, citas, títulos de obras, términos técnicos sin traducción extendida.
3. Si produces un artefacto para un público extranjero o el usuario pide otra lengua, usa esa lengua y declara la excepción en una línea.

## Restricciones
- No traduzcas identificadores, rutas, claves ni comandos.
- No mezcles italiano e inglés en la misma frase sin motivo.
- Respeta los eventuales campos de esquema que requieren texto inglés.

## Verificación
Relee el texto: cada frase para el usuario está en italiano, excepto las excepciones declaradas.