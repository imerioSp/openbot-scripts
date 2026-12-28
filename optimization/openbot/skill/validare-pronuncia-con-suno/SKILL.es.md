---
name: validare-pronuncia-con-suno
description: Ejecuta un A/B real en Suno para saber si una grafía guiada cambia de
  verdad la pronunciación cantada, y luego actualiza los contenidos distinguiendo lo que
  está probado de lo que sigue siendo hipótesis. Úsala cuando debas validar acentos,
  dobles, hiatos u otras correcciones fonéticas antes de publicarlas, o cuando llegan
  nuevos resultados de test.
---

# Validar pronunciación con Suno

## Procedimiento

1. **Pide el ok de créditos y cuenta.** Usa la cuenta y los créditos de Suno solo con autorización explícita. No publiques ni gastes nada más sin ok.
2. **Elige una sola estrofa de prueba**, idéntica para A y B, que contenga las palabras objetivo. Cambia una sola variable cada vez, si no la diferencia no es atribuible.
3. **Define A y B:** A es la grafía normal, B la grafía guiada a verificar (acento, guion, división en sílabas). Anota exactamente las variantes.
4. **Cuenta los créditos antes de generar.** Una generación cuesta N créditos y cada take se suma: calcula cuántas parejas A/B puedes hacer realmente. Con pocos créditos el test sigue siendo una indicación, no una prueba.
5. **Genera con el conector Suno MCP** (creación de audio, espera, análisis, voces). Mantén idénticos estilo, voz y parámetros para A y B.
6. **Compara dentro de la misma pista, con 2 takes por variante.** No compares pistas distintas. Pregúntate solo: ¿ha cambiado la palabra objetivo? Si sí, el caso está probado con resultado; si no, la corrección debe degradarse.
7. **Registra el estado de cada caso:** probado-confirmado, `[testato: nessun effetto]`, incompleto, no probado. No cuentes entre las correcciones activas un caso refutado o sin resultado A/B. Un filtro de copyright o un error no son un resultado: son un test incompleto.
8. **Actualiza los archivos indicados** (versiones cliente IT y EN, o solo las pedidas): quita las correcciones refutadas, marca `[ipotesi]` y `[non testato]`, actualiza el conteo, la sección de resultados, la checklist y los créditos restantes.
9. **No toques el master interno** si la petición afecta solo a las versiones cliente, y **no publiques** sin ok.
10. **Responde con lo que has cambiado** y el nuevo conteo de correcciones activas.

### Reglas para evitar los errores típicos

- Acento (p. ej. palabra Esdrújula o llana): puede no cambiar la salida, porque el modelo a menudo ignora el signo gráfico. No lo presentes como solución sin un A/B.
- Guion: no crea una pausa en las dobles ni en el hiato. No lo propongas como fix automático.
- Dobles: a menudo ya salen geminadas con la grafía normal. Verifica el caso base antes de inventar una grafía guiada.
- Hiato: dos vocales juntas pueden ya estar separadas. Prueba una generación con varios takes, no una sola escucha.
- GL, GN, SC y énfasis: en el test extendido, la grafía guiada (fami-lia, fami-lya, si-nyo-ra, shenza, amooore) no cambió la pronunciación de forma fiable. No las añadas a las correcciones activas sin un nuevo A/B.
- Filtro de copyright: puede bloquear una variante. Señala el caso como incompleto y no deduzcas nada sobre la pronunciación.

## Cómo quiere el usuario el resultado

- Italiano claro, tono directo con el « tú »; en las versiones cliente sin nombres internos, ni cuentas, ni secciones de trabajo.
- Cada corrección tiene un estado explícito: probada (con resultado), hipótesis, o no probada/incompleta.
- Sin números inventados: declara siempre los créditos restantes y lo que falta.
- Conteos coherentes entre título, subtítulo, sección de resultados y checklist (casos totales distintos de las correcciones activas).
- Si actualizas italiano e inglés, mantenlos alineados y con el marcador de idioma correcto.
- Con pocos créditos escribe claramente « indicación, no prueba ».

## Cómo verificar

- Cada caso A/B reporta: variante A, variante B, número de takes, resultado.
- Los casos refutados están marcados `[testato: nessun effetto]` y ninguna corrección refutada sigue listada como activa.
- Correcciones activas = casos totales − casos refutados − casos no probados o incompletos.
- Los créditos restantes están anotados y coherentes con la posibilidad de hacer más tests o no.
- Las versiones cliente no contienen nombres internos; los pasos en otro idioma tienen el marcador `lang` correcto.
- El master interno no ha cambiado si no se pidió y nada se publicó sin ok.
