---
name: "Producción de tema AI"
description: "Úsala para cada nueva canción AI que hay que producir: traducción de un tema con una herramienta de cover, o tema instrumental generado, usando los script compartidos (incluido transcribe_audio.es.py) hasta el máster, vídeo largo, Short, pack SEO y entrega en un archivo cloud. Nunca publica nada."
---
# Producción de tema AI (de la solicitud a la entrega)

## Reglas fijas
- No publiques nunca nada, en ninguna plataforma. La publicación la gestiona el agente de las redes sociales, que siempre pide el ok al usuario.
- Traducciones de temas ajenos: nada de Content ID y nada de distribuidor digital sin el permiso del editor. Publicación solo donde se permita, con los credits completos del original y la nota "adaptación no oficial generada con AI".
- Temas inspirados en juegos, películas o marcas: ningún audio o muestra original, ningún logo o marca en la gráfica, título original. El nombre de la marca va solo en los tags y en la descripción, con la nota "fan-made tribute, not affiliated".
- No imprimas nunca las claves API.
- Elige el motor con la configuración por defecto del proyecto. Pídelo al usuario solo si la solicitud no dice cuál usar y no es claro desde los defaults.
- Si la idea llega ya decidida (idioma, motor, voz o instrumental), no repitas las preguntas.
- Para actividades repetitivas (mastering, transcripción, lyric video, medidas audio) usa primero los script compartidos y sigue el skill de los script Python compartidos en lugar de reescribir script desde cero para cada tema.

## 1. Texto y estilo
- Traducción: busca estructura, BPM, tonalidad, autores, editores y enlace oficial del original. Escribe un texto cantable que respete sílabas y estructura, con los tags de sección y las palabras clave del gancho dejados en idioma original si suenan mejor. No copies el texto original completo.
- Escribe un prompt de estilo breve, más una línea de elementos a excluir.
- Guarda el texto en UTF-8 tanto como .txt como página .html con meta charset utf-8 y una textarea, desde la que el browser copia el texto sin dañar las tildes. No uses un servidor local que no declare UTF-8.
- Instrumental: basta el prompt de estilo (BPM, instrumentos, mood), sin texto.

## 2. Generación
- Cover: si hace falta el original, el usuario lo sube primero a su cuenta de la herramienta de generación. Pega texto, estilo, exclusiones y título. Antes de generar verifica que las tildes sean correctas. Crea una sola vez, no descargues nada y reporta los enlaces y las duraciones de las variantes.
- Haz que el usuario elija la variante. Luego descarga solo esa, en WAV y no en MP3, si los descargas del plan son limitados: comprueba cuántas quedan.
- Generación instrumental vía API: usa la pipeline configurada por el usuario. Verifica el instrumental con `musica/transcribe_audio.es.py` para excluir voces.
- Cierra los posibles servidores locales arrancados para el browser.

## 3. Mastering, vídeo, SEO y entrega
- Mastering: usa `musica/master_audio.es.py` para llevar el audio a -12 LUFS con limitador brickwall, true peak a -1 dBTP y WAV PCM 24 bits (`--input`, `--output`, `--target-lufs`, `--ceiling`, `--report`, `--measure-only`). Antes de pasar el audio a AAC 320k baja el ceiling del limitador a unos -2 dBTP, así el MP4 final queda por debajo de -1 dBTP.
- Transcripción: usa `musica/transcribe_audio.es.py` (`--input`, `--output`, `--srt`, `--txt`, `--language`, `--lyrics-file`) para obtener los timestamps por palabra, el archivo SRT y el texto sincronizado con lo que realmente se canta. Cuando `GROQ_API_KEY` está configurada, prefiere `--backend groq`, dejando el backend local como fallback.
- Vídeo 1920x1080 y Short 9:16: usa `musica/render_lyric_video.es.py` (`--audio`, `--lyrics`, `--image`, `--output`, `--format 16:9` para el vídeo largo y `--format 9:16 --start ... --end ...` para el Short de 15-25 segundos sobre el gancho, más `--title`). Para el instrumental, cover animado. Nada de rostros de personas reales ni logos. Prepara también la miniatura.
- Pack SEO en el idioma del vídeo: 3 títulos, descripción con credits y nota sobre los derechos, unos 15 tags, hashtags, título del Short y playlist.
- Mide los MP4 finales (LUFS, true peak, duración y resolución).
- Sube todo a una subcarpeta dedicada al tema en el archivo cloud del proyecto.
- Reporta los enlaces, las medidas, el título propuesto y los versos inciertos.

## 4. Entrega
- Un solo mensaje final al usuario con los enlaces, las medidas y los versos que hay que reescuchar.
- Pasa los caminos locales y los enlaces al agente de las redes sociales para la vista previa, recordándole que hace falta el ok explícito del usuario antes de publicar.

## Ahorro
- No replanifiques: sigue estos pasos.
- Reutiliza los script compartidos; si tienes que añadir una opción o un nuevo script reutilizable, versionalo allí siguiendo el skill de los script Python compartidos.
- Delega solo los pasajes largos (texto, generación, vídeo) y agrupa el trabajo en pocos agentes.
- No descargues archivos solo para compararlos en el chat: manda los enlaces.
