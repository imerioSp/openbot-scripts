# openbot-scripts

Scripts CLI reutilizables y skills de OpenBot / Grok. Instalables por idioma — **predeterminado: inglés**.

## 1. Obtén el repositorio

```bash
git clone https://github.com/imerioSp/openbot-scripts.git
cd openbot-scripts
```

## 2. Instala

```bash
# Linux/macOS
python3 -m venv .venv && source .venv/bin/activate
python3 -m pip install -e .            # base: requests
python3 -m pip install -e ".[all]"     # todos los extras (opcional)
```

```powershell
# Windows
py -m venv .venv; .venv\Scripts\Activate.ps1
py -m pip install -e ".[all]"
```

Requiere Python 3.10+. También puedes ejecutar los scripts sin instalar: `python3 <script> --help` (solo `pip install requests`).

## 3. Elige un idioma (predeterminado: inglés)

Los archivos se publican por idioma con un sufijo. Idioma predeterminado = inglés (en).

| ¿Qué | Canónico / predeterminado | Otros idiomas |
|---|---|---|
| Scripts de Python | `nome.it.py` (italiano, canónico: cubierto por los tests) | `nome.en.py`, `nome.fr.py`, `nome.es.py`, `nome.de.py`, `nome.pt.py` |
| Skills | `SKILL.it.md` | `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md` |
| README / docs | `README.md` (predeterminado EN) | `README.en.md`, `README.it.md`, `README.fr.md`, `README.es.md`, `README.de.md`, `README.pt.md` |

Para usar un idioma, copia solo los archivos con ese sufijo (más los módulos compartidos `common/openbot_io.es.py`, `common/cli_wrap.es.py` si un script los necesita):

```bash
# Ejemplo: usar archivos de skill en francés
cp optimization/openbot/skill/<slug>/SKILL.fr.md <target>/
```

```bash
# Ejemplo: usar archivos de script en inglés
cp common/llm/free_llm.en.py <target>/
```

Convención completa: `i18n/README.md`. Los scripts conservan el mismo comportamiento y los mismos parámetros CLI en todos los idiomas; solo cambia el texto dirigido al usuario. Nunca se traducen: lógica, claves JSON, nombres de variables de entorno, nombres de herramienta/agente/variable ni rutas.

## 4. Catálogo de scripts — descargar, instalar, usar

Cada fila: script, qué hace, comando rápido de instalación/uso. Los detalles completos (beneficios, cómo, cuándo, códigos de salida) están en `docs/<name>.md`.

| Área | Script | Qué hace | Uso rápido |
|---|---|---|---|
| LLM | `common/llm/free_llm.es.py` | Llamar a un LLM gratuito (OpenRouter, Gemini, Groq, Cloudflare, Vercel, OVH) desde la CLI | `python3 common/llm/free_llm.es.py --provider openrouter --prompt "..."` |
| LLM | `common/llm/headroom_compress.es.py` | Comprimir registros / JSON / texto para reducir tokens | `python3 common/llm/headroom_compress.es.py file.log --stats` |
| Documentación | `common/docs/trafilatura_extract.es.py` | Extraer el texto principal de una URL / archivo HTML / entrada estándar | `python3 common/docs/trafilatura_extract.es.py --url https://example.com` |
| Documentación | `common/docs/normattiva_md.es.py` | Convertir leyes italianas (Akoma Ntoso XML / normattiva.it) a Markdown | `python3 common/docs/normattiva_md.es.py --input legge.xml --output legge.md` |
| Documentación | `common/docs/markitdown_convert.es.py` | Convertir PDF / DOCX / XLSX / HTML / CSV a Markdown | `python3 common/docs/markitdown_convert.es.py doc.pdf --output doc.md` |
| Documentación | `common/docs/docling_convert.es.py` | Convertir PDF con tablas complejas a Markdown o JSON | `python3 common/docs/docling_convert.es.py tabella.pdf --format json` |
| Documentación | `common/docs/context7_docs.es.py` | Descargar documentación actualizada de una biblioteca pública desde Context7 | `python3 common/docs/context7_docs.es.py --library zod --topic schema` |
| Datos | `common/data/duckdb_query.es.py` | Ejecutar consultas SQL de DuckDB en archivos CSV / JSON / Parquet | `python3 common/data/duckdb_query.es.py --input d.csv --query "SELECT * FROM input"` |
| SEO | `common/seo/seo_audit.es.py` | Auditoría técnica SEO + GEO de un sitio | `python3 common/seo/seo_audit.es.py https://example.com` |
| SEO | `common/seo/siteone_crawler.es.py` | Rastrear y analizar un sitio | `python3 common/seo/siteone_crawler.es.py https://example.com` |
| SEO | `common/seo/lighthouse_audit.es.py` | Auditoría Lighthouse de una página | `python3 common/seo/lighthouse_audit.es.py https://example.com` |
| QA | `common/qa/axe_audit.es.py` | Auditoría de accesibilidad WCAG con axe-core | `python3 common/qa/axe_audit.es.py https://example.com` |
| Sociales | `common/social_api.es.py` | Publicar / gestionar YouTube, Instagram, TikTok | `python3 common/social_api.es.py youtube status VIDEO_ID` |
| Tendencias | `common/trend/youtube_trends.es.py` | Buscar videos y sugerencias de YouTube | `python3 common/trend/youtube_trends.es.py suggest "query"` |
| Tendencias | `common/trend/google_trends.es.py` | Comparar el interés de búsqueda entre palabras clave | `python3 common/trend/google_trends.es.py ...` |
| Tendencias | `common/trend/collect_public_feeds.es.py` | Recopilar feeds de Hacker News / GitHub / Reddit / RSS | `python3 common/trend/collect_public_feeds.es.py --days 1` |
| Tendencias | `common/trend/tavily_search.es.py` | Búsqueda web y extracción con Tavily | `python3 common/trend/tavily_search.es.py --mode search --query "..."` |
| Música | `common/musica/master_audio.es.py` | Masterizar una pista a WAV PCM de 24 bits | `python3 common/musica/master_audio.es.py -i in.wav -o out.wav` |
| Música | `common/musica/transcribe_audio.es.py` | Transcribir audio con marcas de tiempo por palabra | `python3 common/musica/transcribe_audio.es.py -i in.wav -o out.json` |
| Música | `common/musica/render_lyric_video.es.py` | Crear un video con letra (16:9 / 9:16 / 1:1) | `python3 common/musica/render_lyric_video.es.py --audio a.wav --lyrics l.srt` |
| Fiscal | `common/fisco/simulazione_royalty_2026.es.py` | Simular IRPEF + recargos sobre ingresos extra (sin número de IVA) | `python3 common/fisco/simulazione_royalty_2026.es.py --lordi 1000 3000` |
| Fiscal | `common/fisco/simulazione_piva_ordinaria_2026.es.py` | Comparar el neto con / sin número de IVA ordinario italiano | `python3 common/fisco/simulazione_piva_ordinaria_2026.es.py --utili 3000 5000` |
| Grok | `optimization/grok/config/audit_grokbot.es.py` | Auditoría de solo lectura de bots, skills, variables de entorno, repositorio git | `python3 optimization/grok/config/audit_grokbot.es.py --json` |
| OpenBot | `optimization/openbot/scripts/monitoraggio_token/monitoraggio_token.es.py` | Monitoreo diario del uso de tokens | `python3 .../monitoraggio_token.es.py` |
| OpenBot | `optimization/openbot/scripts/activepieces/activepieces.es.py` | Optimización de flujos de Activepieces | `python3 .../activepieces.es.py` |
| OpenBot | `optimization/openbot/scripts/agno/agno-memory.es.py` | Memoria de Mem0 + esquema de prompt | `python3 .../agno-memory.es.py` |
| OpenBot | `optimization/openbot/scripts/hermes/skills-patterns.es.py` | Extraer patrones de prompt recurrentes | `python3 .../skills-patterns.es.py` |
| OpenBot | `optimization/openbot/scripts/langgraph/chain-redesign.es.py` | Rediseñar cadenas de agentes como DAG | `python3 .../chain-redesign.es.py` |
| OpenBot | `optimization/openbot/scripts/openclaw/openclaw.es.py` | Enrutar intenciones de chat a controladores | `python3 .../openclaw.es.py` |
| OpenBot | `optimization/openbot/scripts/pydantic-ai/schemas.es.py` | Esquemas tipados para prompts / uso | `python3 .../schemas.es.py` |
| OpenBot | `optimization/openbot/scripts/smolagents/smolagents.es.py` | Optimización / compactación de prompts | `python3 .../smolagents.es.py` |
| OpenBot | `optimization/openbot/scripts/triage_jira/triage_jira.es.py` | Triaje rápido de incidencias de Jira de MYP | `python3 .../triage_jira.es.py` |
| OpenBot | `optimization/openbot/scripts/modal-embed-memories.es.py` | Regenerar incrustaciones de memoria a JSON secundario | `python3 .../modal-embed-memories.es.py` |
| OpenBot | `optimization/openbot/scripts/modal_embedding_integration.es.py` | Guardar / buscar incrustaciones de memoria (Modal + coseno) | `python3 .../modal_embedding_integration.es.py` |
| OpenBot | `optimization/openbot/skill/report-consumi-agenti/scripts/usage_report.es.py` | Informe de uso de agentes | `python3 .../usage_report.es.py` |
| Común | `common/prompt_audit_periodic.es.py` | Auditoría periódica del tamaño de prompts/AGENTS.md (caracteres, tokens estimados) | `python3 common/prompt_audit_periodic.es.py --help` |
| Compartidos | `common/cli_wrap.es.py` | Módulo wrapper de CLI (resolución de binarios, códigos de salida, tiempo de espera) | importado por otros scripts |
| Compartidos | `common/openbot_io.es.py` | Módulo de E/S compartido (CSV seguro, escritura atómica) | importado por otros scripts |

## 5. Catálogo de skills — descargar, instalar, usar

151 skills reutilizables de OpenBot / Grok, cada una en `optimization/openbot/skill/<slug>/` (o `optimization/grok/skills/`). Cada carpeta de skill tiene `SKILL.<lang>.md` (6 idiomas) y una guía en `docs/skill-<slug>.md`. La documentación de los scripts en `optimization/openbot/scripts/<slug>/` usa `README.<lang>.md` (no son skills).

Instala una skill:

```bash
cp -r optimization/openbot/skill/<slug>/ <target-workspace>/
# luego leer SKILL.<lang>.md y seguir los pasos
```

Tabla completa de skills: `optimization/openbot/skill/README.md` (nombre, ruta, qué hace, cuándo usarla).

## 6. Cómo usar un script

```bash
python3 <script> --help          # shows options (where supported)
python3 <script> <args>          # run it
```

Los scripts leen secretos solo de variables de entorno o de un archivo `.env` local (nunca del repo). Códigos de salida: 0 ok, 1 error, 2 argumentos no válidos, 124 tiempo de espera.

## 7. Cómo usar una skill

1. Copia la carpeta de la skill `optimization/openbot/skill/<slug>/` (o `optimization/grok/skills/<slug>/`) en tu área de trabajo del agente.
2. Lee `SKILL.<lang>.md` (predeterminado: `en`) y sigue los pasos en orden.
3. Adapta las referencias a tu contexto (usuarios, servicios, nombres).
4. Opcionalmente, pídele a un agente: "usa la skill `<slug>` para esta tarea".

## 8. Documentación detallada (docs/)

Cada script y skill tiene un archivo detallado y legible para humanos en `docs/`:
- scripts: `docs/<name>.md` — propósito, beneficios, dependencias, cómo usar, cuándo usar, ejemplos, códigos de salida.
- skills: `docs/skill-<slug>.md` — propósito, cuándo usar, cómo usar, ejemplo.

Lee la tabla de skills para los enlaces: `optimization/openbot/skill/README.md`.

## Variables de entorno (solo nombres; los valores en env o `.env`, nunca en el repo)

`YT_CLIENT_SECRETS_FILE`, `YT_TOKEN_FILE`, `YT_API_KEY`, `IG_ACCESS_TOKEN`, `IG_BUSINESS_ACCOUNT_ID`, `IG_GRAPH_VERSION`, `IG_GRAPH_BASE`, `TIKTOK_ACCESS_TOKEN`, `TIKTOK_API_BASE`, `TIKTOK_PRIVACY_LEVEL`, `SOCIAL_QUEUE_FILE`, `YOUTUBE_API_KEY`, `GITHUB_TOKEN`, `GH_TOKEN`, `COLLECT_USER_AGENT`, `AGENT_DATA_DIR`, `AUDIT_*`, `OPENROUTER_API_KEY`, `GEMINI_API_KEY`, `GROQ_API_KEY`, `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`, `AI_GATEWAY_API_KEY`, `VERCEL_OIDC_TOKEN`, `OVH_AI_ENDPOINTS_ACCESS_TOKEN`, `TAVILY_API_KEY`, `CONTEXT7_API_KEY`, `DOCLING_BIN`, `OPENBOT_DB`, `RELIABILITY_DAYS`.

## Seguridad

- Sin tokens hardcodeados: solo variables de entorno o `--env-file`.
- Los tokens se enmascaran en los errores.
- Los archivos `.env`, tokens, de cola y de bloqueo se excluyen de `git`.
- Las publicaciones son reales: usa `--dry-run` para probar.

## Apoya el proyecto

openbot-scripts es gratuito y de código abierto. Si te ahorra tiempo, un café pequeño ayuda a mantener los scripts y las skills: [ko-fi.com/imeriosp](https://ko-fi.com/imeriosp).

- Ko-fi sirve para una donación puntual o mensual; la alternativa es [PayPal.Me](https://www.paypal.me/ispagnuolo). El botón **Sponsor** de GitHub lee los mismos enlaces desde `.github/FUNDING.yml`.
- Las donaciones pasan por esas plataformas, con sus propias condiciones: este repositorio no ve ni guarda tus datos de pago.
