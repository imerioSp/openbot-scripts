---
name: pacchetto-songwriting
description: Define el pack de salida de un tema (metadatos, letras, SEO social, cover art) y las guías por canal ItPhonk, spim ai project y traducciones. Úsala cuando prepares o revises un tema antes de la producción.
---

# Pack songwriting

## Cuándo usarla
Antes de generar o revisar un tema: fija los campos de salida, la línea guía del canal y el prompt de cover art. No sustituye la producción (Suno/Gemini), la complementa.

## Regla de idioma
- Notas de producción, arreglo y prompt de cover art: en inglés.
- Letra y caption: en el idioma del mercado target.
- Si el mercado no está declarado, pídelo en una sola ficha antes de escribir.

## Campos de salida (todos obligatorios)
- `title`: título breve y viral.
- `bpm`: entero coherente con el género.
- `key`: tonalidad (ej. « F Minor »).
- `mood`: descripción breve.
- `music_specifications`: detalles para la generación de audio (tempo, instrumentos, batería, bajo, synth, voz, progresión, producción).
- `lyrics_and_arrangement`: estructura completa con tags `[Intro] [Chorus] [Verse 1] [Pre-Chorus] [Verse 2] [Bridge] [Outro]`, cues de producción en inglés y letra en el idioma del mercado.
- `youtube_titles`: exactamente 3 títulos de alto CTR, 45-65 caracteres, meme/keyword exacta en los primeros 35, nada de clickbait engañoso.
- `best_youtube_title_index` (0-2) y `youtube_title_rationale`.
- `hook_variants`: 3 variantes de gancho, máx 3 palabras cada una.
- `youtube_description`: SEO, gancho en las primeras 2 líneas, 3-5 hashtags apuntados al final.
- `tiktok_caption`: query buscable (título + meme/género + use-case) en los primeros 100 caracteres, CTA breve, 3-5 hashtags de nicho (nada de #fyp/#foryou/#viral).
- `instagram_caption`: primera línea bajo 90 caracteres, 2-3 líneas keyword-rich, CTA DM-compañero, 3-5 hashtags apuntados.
- `threads_post`: conversacional, máx 320 caracteres, pregunta directa, máx 1 hashtag.
- `hashtags`: 10 hashtags apuntados, sin `#`.
- `thumbnail_hook`: 2-3 palabras EN MAYÚSCULAS de alto CTR.
- `cover_art_prompt`: prompt de imagen en inglés, detallado (ver abajo).

## Hook y viralidad
- Hook rápido en 3-5 segundos: elemento de audio inusual, gancho verbal o drop raro.
- Contraste estético/semántico: letra irónica sobre producción épica.
- Secciones memeables con Break + Drop para el UGC.
- POV en primera persona, micro-experiencias reconocibles con giro humorístico.

## Guías por canal
### ItPhonk
- Hook con cita cult italiana en los primeros 3 segundos; drop 132-145 BPM con 808s distorsionados y voz hiper-energética.
- Título SEO solo italiano: « Citazione Cult » + « Funk »; nada de títulos bilingües.
- Replica los formats top; evita los nombres ya descartados (ejemplo: Enrico Papi).
- Si la retention 0-3s es débil, adelanta el drop y sube la energía vocal.

### spim ai project
- Trends snack/food globales exact-name, Eurodance 128-150 BPM; título 100% nombre de producto viral.
- Hook y drop en los 0-3 segundos: vocal hype o crunch.
- Evita comidas genéricas o ambiguas sin hook.

### Traducciones
- Release monolingüe: un solo target (IT, CS, ES, EN, DE, FR); prohibidos títulos bilingües o versiones múltiples en el mismo release.
- Localiza letra y fonética, no BPM ni fórmula dance; mantén el gancho original.
- Mantén los estribillos virales y la métrica en el idioma de llegada.

## Cover art
El `cover_art_prompt` debe describir:
- sujeto central icónico e hiperreconocible, legible también a 64x64 px;
- cámara 1:1 editorial, poca profundidad de campo, fondo limpio;
- rim lighting dramático y separación nítida luces/sombras;
- palette dual-tone saturada con un solo acento dominante;
- restricciones técnicas explícitas: « no text inside the image », « no watermarks », « 3000x3000px resolution ».

Prohibición absoluta de texto, letras, números, logos o badges en la imagen.

## Ejemplos
Usa pocos ejemplos reales: 2 temas ganadores del catálogo (replica energía, claridad y formato) y 1 anti-ejemplo (evita defectos y estilo descartado). Nada de listas largas.

## Verificación
- Todos los campos están presentes y no vacíos.
- 3 títulos de YouTube, 3 hooks, 10 hashtags; longitudes respetadas.
- Prompt de cover sin texto y con 3000x3000px.
- Letra en el idioma del mercado, notas de producción en inglés.