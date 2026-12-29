---
name: seo-audit
description: "Auditoría SEO automática de un sitio web: HTTP, robots, sitemap, meta, canonical, hreflang, JSON-LD, rendimiento y estado en Google Search Console y Bing. Úsala cuando necesites verificar o mejorar la indexación de un sitio web."
---

# Auditoría SEO automática

## Objetivo
Un informe priorizado: qué bloquea la indexación o el crecimiento orgánico, con una corrección concreta y el impacto estimado. Sin lista de comprobación sin procesar: cada punto se ejecuta y se verifica.

## Procedura
1. **Alcance**: URL base, idiomas, objetivo (motor, país, palabras clave principales). Si falta, pídelo una sola vez.
2. **HTTP**: códigos de estado (200 en las páginas principales, 404 real para las inexistentes, sin soft 404), un solo redirect a https y al dominio canónico, compresión gzip/brotli.
3. **Indexación**: `robots.txt` (bots permitidos, línea `Sitemap:`), `sitemap.xml` válido y completo (última modificación, hreflang coherente), canonical autorreferente en cada URL, hreflang recíproco y equilibrado con `x-default`, meta robots, sitemap enviado a Google Search Console y Bing.
4. **Meta y contenido**: title y description distintos y con la longitud adecuada (≈55/155 caracteres), un solo H1, imágenes con alt, texto presente también sin JS.
5. **Datos estructurados**: JSON-LD analizable (`json.loads`) y pertinente (WebSite, Organization/Person, contenido del sitio); añade `inLanguage` y contactos si faltan.
6. **Social**: Open Graph y Twitter Card con URL canónica e imagen.
7. **Rendimiento**: `lighthouse <url> --chrome-flags="--headless" --output json --output-path=/tmp/opencode/lh.json` (o `geo audit --url <url>`); lee las auditorías individuales, no solo la puntuación.
8. **Search Console y Bing**: con los conectores `GOOGLE_SEARCH_CONSOLE_*` y `BING_WEBMASTER_TOOLS_*` verifica la propiedad, el sitemap registrado y el estado de las URLs principales (p. ej. "Crawled – currently not indexed"). Envía sitemaps y URLs que falten; no declares indexación sin resultado del conector.
9. **Palabras clave y contenido**: para la estrategia usa `gtfa` (`--geo IT --json`, lote para varios términos); construye el plan editorial sobre la demanda real.
10. **Multilingüe**: en cada idioma title/description/H1 en el idioma correcto, `html lang` correcto, canonical y hreflang coherentes con la URL servida.

## Salida
- Tabla: `área | comprobación | resultado | impacto | corrección | prioridad` (prioridad: bloqueante/alta/media/baja).
- Máximo 10 filas, lo más grave primero. Si una comprobación no se puede ejecutar, dilo en lugar de inventar.

## Verificación
- Cada fila tiene un resultado medido con un comando o una herramienta, no deducido.
- Ninguna afirmación sobre indexación, ranking o tráfico sin confirmación de Search Console, Bing o gtfa.
- Las correcciones propuestas son aplicables por FrontendBot/BackendBot sin ambigüedad.
