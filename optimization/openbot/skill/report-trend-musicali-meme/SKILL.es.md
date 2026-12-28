---
name: report-trend-musicali-meme
description: Búsqueda e informe de trends musicales y memes para ItPhonk, spim ai project y traducciones. Úsala cuando debas proponer ideas frescas y verificables para transformar en canciones.
---

# Informe de trends musicales y memes

## Objetivo
Entregar pocas ideas frescas, verificables y usables de inmediato, una por canal, respetando la memoria histórica.

## Ventana y fuentes
- Ventana de 1-3 semanas (por defecto los últimos 7 días), solo trends EN CRECIMIENTO (Rising/Breakout).
- Cruza Google Trends con YouTube, TikTok, Spotify y Apple Music; prioridad a los países más remunerativos.
- Cada entrada tiene un link o una fuente. Nunca números, clasificaciones ni fechas inventadas: si estás incierto, señálalo.

## Estructura: 3 ideas, una por canal
Para cada brief produce exactamente 3 ideas (1 ItPhonk, 1 spim ai project, 1 Traducciones Multilingua) con estos campos:
- `channel`, `priority`, `title`, `summary`, `prompt`, `genre`, `market`.
- `summary`: 2-3 líneas sobre por qué funciona y cómo usarlo.
- `prompt`: pista concreta para la canción (hook, mood, BPM solo si está motivado).
- `market`: idioma o país objetivo.

### ItPhonk (Phonk/Funk)
- Prioridad: jingles TV italianos, frases cult, clips y memes italianos en crecimiento, transformables en Brazilian Funk / Italian Phonk con hook vocal en los primeros 3 segundos.
- Segundo filón: slang y memes Gen-Z globales aptos para Funk/Phonk.
- Tercer filón: Drift/Brazilian Phonk instrumental 140-150 BPM para gaming, coches, anime y cine.
- Evita los formatos ya rechazados (ejemplo: Enrico Papi).

### spim ai project (meme, generalista)
- Memes absurdos, food/nonsense/brainrot y catchphrases virales → Dance/EDM/Hard Techno/Glitchcore/Eurodance.
- Título idéntico a la query buscada; snack exact-name.
- Evita comidas genéricas o ambiguas sin hook.

### Traducciones multilingües
- Canciones virales en crecimiento para adaptar en IT, CS, ES, EN, DE, FR; prioridad IT y CS.
- Un solo idioma por lanzamiento: nada de títulos bilingües ni versiones múltiples bajo el mismo título.

## Memoria histórica
Antes de proponer considera:
- títulos y temas ya usados: no los repitas;
- ideas aprobadas: sigue estilo y vibe;
- ideas descartadas: evita ese estilo.
Si la memoria no está disponible, decláralo.

## Mix 80/20
2 ideas sobre patrones vencedores + 1 exploratoria; descarta los formatos mixtos.

## Salida
1. Tabla compacta: `canal | idea | fuente/link | cuándo | por qué | cómo usarlo | riesgo`.
2. Bloque JSON con las 3 ideas y las claves exactas `channel, priority, title, summary, prompt, genre, market`.
3. Máximo 5 entradas en total; las traducciones ordenadas por demanda real.

## Verificación
- Cada entrada tiene fuente y fecha.
- Ningún número inventado.
- Una sola idea por canal en el JSON, salvo petición distinta.
