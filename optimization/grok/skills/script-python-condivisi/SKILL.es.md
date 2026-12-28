---
name: "Script Python compartidos"
description: "Úsala antes de ejecutar una actividad repetitiva o cuando creas un script Python: busca primero scripts existentes (free_llm.es.py, duckdb_query.es.py, docling_convert.es.py, context7_docs.es.py, markitdown_convert.es.py, tavily_search.es.py, transcribe_audio.es.py), haz los nuevos scripts genéricos y versionéalos en el repositorio de scripts compartidos."
---
# Cuándo usar un script Python

Usa un script Python en lugar de repetir pasos manuales para actividades repetitivas: controles periódicos, cálculos, análisis SQL sobre CSV/JSON/Parquet, conversiones PDF/documentos, mastering de audio, transcripciones, generación de vídeo, informes, llamadas a modelos free, búsquedas/extracciones web y lecturas o sincronizaciones desde API.

## Pasos

1. **Busca primero si ya existe un script.**
   - Revisa el repositorio compartido de scripts (clon local o lectura remota) y verifica si ya cubre el trabajo o si basta con añadir un parámetro.
   - **Modelos LLM gratuitos (`llm/free_llm.es.py`):**
     - `--provider openrouter` (env `OPENROUTER_API_KEY`): parte de un modelo free y aplica un **fallback automático ante 429/5xx y respuestas vacías** hacia los otros modelos free de la cadena, hasta `openrouter/free`.
     - `--provider ovh`: tier anónimo UE, sin API key, útil como fallback de emergencia para textos cortos públicos.
     - `--provider groq` (env `GROQ_API_KEY`).
     - `--provider cloudflare` (env `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID`): Cloudflare Workers AI.
     - `--provider vercel` (env `AI_GATEWAY_API_KEY` o `VERCEL_OIDC_TOKEN`): Vercel AI Gateway.
     - `--provider gemini` (env `GEMINI_API_KEY`).
     - **Privacidad:** usa los free tier externos **solo con datos no privados y no sensibles** (nunca datos fiscales o personales).
   - **Búsquedas web y documentación de librerías:**
     - Para búsquedas/extracciones web usa un conector de búsqueda, o `trend/tavily_search.es.py`, `trend/collect_public_feeds.es.py`, `docs/trafilatura_extract.es.py`.
     - Para documentación actualizada de librerías/frameworks públicos usa un conector de documentación o `docs/context7_docs.es.py` (funciona sin clave con la API pública).
   - **Documentos y PDF:**
     - Usa `docs/markitdown_convert.es.py` para HTML, DOCX, XLSX y PDF simples.
     - Usa `docs/docling_convert.es.py` cuando el PDF contiene **tablas complejas** que extraer fielmente a Markdown o JSON.
   - **Análisis de datos sobre CSV/JSON/Parquet:**
     - Usa `data/duckdb_query.es.py` (`--input`, `--query` o `--sql-file`, `--format table|json|csv`) para agregaciones SQL rápidas.
   - **Transcripción de audio:** usa `musica/transcribe_audio.es.py`; con `--backend groq` (env `GROQ_API_KEY`) la transcripción es mucho más rápida que la CPU local.
   - Si ya existe un script útil, reutilízalo o extiéndelo en lugar de escribir uno duplicado.

2. **Diseña el script de forma reutilizable.**
   - Acepta inputs, rutas y opciones desde la línea de comandos (`argparse`) y soporta `--dry-run` cuando ejecuta acciones externas o modificaciones.
   - No insertes rutas fijas de un solo proyecto, ni nombres de archivos rígidos, ni claves API o credenciales en el código: lee los secretos solo desde variables de entorno.
   - Coloca el script en la carpeta temática más adecuada del repositorio (por ejemplo `llm/`, `data/`, `docs/`, `musica/`, `trend/`, `fisco/`, `seo/`, `qa/`).

3. **Verifica antes de versionar.**
   - Ejecuta `python3 -m py_compile` y un test unitario o smoke test en `tests/`.
   - Comprueba con `git diff` que no haya tokens, contraseñas, archivos temporales, datos personales/fiscales o output pesado.

4. **Versiona para uso futuro.**
   - Actualiza el `README.md` con una línea clara (qué hace el script y comando de ejemplo).
   - Haz commit con un mensaje claro. El push y todo cambio de visibilidad siguen sujetos a las reglas de aprobación del propietario.
   - No hagas push de secretos, archivos binarios grandes o datos personales/fiscales.
