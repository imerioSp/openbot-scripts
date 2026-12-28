---
name: Audit de metadatos de YouTube
description: Optimiza título, descripción, tags, idioma y comentario fijado de un video de YouTube usando métricas reales y diagnóstico automático. Úsala cuando un video esté bajo rendimiento o antes de republicar sus metadatos.
---

# Audit de metadatos de YouTube

## Cuándo usarla
Cuando debas revisar los metadatos de un video o Short de YouTube (título, descripción, tags, idioma, categoría, comentario fijado) partiendo de datos reales.

## Inputs necesarios
- Canal (`spim ai project` / `ItPhonk`) y tipo (video/Short).
- Título, descripción y tags actuales; categoría; idioma del título y del audio.
- Views, views/día, likes, engagement.
- Diagnóstico automático (`sleeping_gem`, `lang_mismatch`, `cannibalization`, ...).
- Líneas guía aprendidas del canal.

Si faltan metadatos o métricas, pide solo lo necesario en una tarjeta.

## Líneas guía aprendidas del canal
Si están disponibles las líneas guía aprendidas del canal (JSON versionado), úsalas como override específico citando versión y fecha: pueden precisar longitudes, fórmulas de título y hashtags, pero no contradicen las prohibiciones ni cambian los hechos del video ni los links existentes.

## Procedimiento
1. **Título** (CTR + SEO mobile):
   - keyword principal en los primeros 35-45 caracteres; longitud ideal 45-70;
   - refleja la query real en YouTube/TikTok/Spotify, sin clickbait engañoso;
   - en los Short mantén `#Shorts` al final.
2. **Descripción** (SEO semántico):
   - primeros 150 caracteres: 1-2 frases naturales con el keyword primario y secundario;
   - justo después los links existentes (Spotify, playlist, otros idiomas, créditos): nunca elimines una URL ya presente;
   - en las lyrics quita toda nota o indicación entre paréntesis redondos: solo los versos cantados;
   - cierra con exactamente 3-5 hashtags dirigidos, los 3 más importantes primero.
3. **Tags** (desambiguación y long-tail): 10-15 tags limpios, total < 480 caracteres; queries exactas, variantes sin acentos o con errores comunes, título original en lengua nativa para covers/tradicciones, subgénero y contexto de uso.
4. **Configuraciones**: `category_id = "10"` (Music); códigos ISO coherentes para `default_language` y `default_audio_language`.
5. **Comentario fijado**: una breve pregunta en el idioma del video.
6. **Diagnóstico**:
   - `sleeping_gem` → empuja el CTR de título y miniatura, sin cambiar el tema;
   - `lang_mismatch` → alinea los dos idiomas con los metadatos reales;
   - `cannibalization` → diferencia el ángulo, el subgénero y el hook del video gemelo.

## Prohibiciones
- No inventes views, fechas, precios o URL.
- No elimines links o créditos existentes.
- No cambies los hechos del video (canción, idioma, artista).
- Ningún clickbait que el contenido no sostiene.

## Salida (JSON)
{
  "title": "5-100 char",
  "description": ">= 20 char, URL preservadas y 3-5 hashtags finales",
  "tags": ["10-15 tags, total < 480 char"],
  "category_id": "10",
  "default_language": "ISO 2-5 char",
  "default_audio_language": "ISO 2-5 char",
  "pinned_comment": "5-300 char, pregunta breve",
  "rationale": "10-400 char, en italiano"
}

## Verificación
- [ ] Título entre 45-70 caracteres con el keyword en los primeros 35-45 (o el motivo si es más corto).
- [ ] Todas las URL y los créditos originales están presentes.
- [ ] Ningún paréntesis residual en las lyrics.
- [ ] 10-15 tags y menos de 480 caracteres en total.
- [ ] 3-5 hashtags, los 3 más importantes primero.
- [ ] Idiomas ISO coherentes con título y audio.