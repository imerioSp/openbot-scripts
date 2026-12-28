---
name: Audit miniatura de YouTube
description: Evalúa una miniatura de YouTube 16:9 (legibilidad, contraste, sujeto, texto) y, si hace falta, propone un concept mejor con texto overlay y badge. Úsala cuando debas decidir si rehacer la portada de un video.
---

# Audit miniatura de YouTube

## Cuándo usarla
Cuando tienes una miniatura existente 16:9 y debes entender si ya es fuerte o hay que rehacerla para aumentar el CTR.

## Inputs necesarios
- Imagen de la miniatura (mírala de verdad).
- Título, canal y visualizaciones del video.

Si la imagen falta o no es legible, dilo y pídelo: no juzgues desde el título.

## Procedimiento
1. Mira la miniatura a tamaño teléfono (~168x94 px): ¿se reconoce el sujeto? ¿se lee el texto?
2. Evalúa: contraste sujeto/fondo, enfoque, espacio vacío, texto cortado o genérico, presencia de logos o caras reales, coherencia con el título.
3. `already_optimized = true` (es decir `suggest_new_thumbnail = false`) SOLO si es visualmente fuerte, legible y bien cuidada. Si parece un borrador, apagada, confusa o mejorable para el CTR, responde `false`.
4. Si `false`, diseña el concept:
   - sujeto central icónico, legible en pequeño;
   - texto overlay máx 2-3 palabras en mayúsculas, de alto impacto;
   - un badge breve (ej. "NEW", el BPM, el idioma) solo si añade información;
   - prompt de imagen en inglés, detallado, con "no text inside the image" (el texto es overlay separado), "no watermarks", formato 16:9.
5. Composición (principios aprendidos de resultados reales):
   - sujeto focal en el tercio derecho con rim light neto; safe zone libre abajo a la derecha para timestamps/overlays nativos;
   - tercio izquierdo limpio y de alto contraste, porque acogerá el texto promocional;
   - overlay sintético (2-4 keywords) con fuentes sólidas, legible a tamaño teléfono;
   - color grading coherente con el género: neón/oscuro para Phonk, tonos saturados y vivos para dance/pop;
   - elementos gráficos pertinentes a lore/franchise y al mood musical, nunca decoraciones genéricas.
6. No inventes datos: título, canal y views son los proporcionados.

## Prohibiciones
- Caras de personas reales y logos/marcas conocidas.
- Texto dentro de la imagen generada: el texto es overlay.
- Juicios basados solo en el título o las views.
- Prompts vagos ("cool cover"): describe sujeto, encuadre, luz, color.

## Salida (JSON)
{
  "rationale": "10-200 char, en italiano: qué no funciona o por qué está bien",
  "suggest_new_thumbnail": true,
  "thumbnail_prompt": "prompt de imagen en inglés, si true",
  "thumbnail_title_text": "texto overlay, máx 3 palabras",
  "thumbnail_hook": "concepto visual en pocas palabras",
  "thumbnail_badge": "badge breve, o cadena vacía"
}

## Verificación
- [ ] El juicio deriva de la imagen, no del título.
- [ ] `true` solo si la miniatura ya es fuerte y legible.
- [ ] Ninguna cara real, logo o texto dentro del prompt de imagen.
- [ ] El prompt especifica 16:9, sujeto, luz y paleta.