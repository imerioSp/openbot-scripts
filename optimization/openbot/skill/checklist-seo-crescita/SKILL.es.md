---
name: checklist-seo-crescita
description: "Checklist SEO técnico y plan de crecimiento orgánico para web app,
  incluida la búsqueda de keywords con gtfa y el audit con la herramienta compartida
  seo-audit. Úsala cuando debas definir o verificar indexación, keywords,
  contenidos y medición SEO."
---

# Checklist SEO y crecimiento orgánico

## Objetivo
Señalar las acciones SEO prioritarias que traen tráfico cualificado, sin prometer ranking.

## Procedimiento
1. **Técnico/indexación**: revisa robots.txt, sitemap.xml, canonical, meta title/description, heading, URL limpias, Open Graph, datos estructurados, status codes, noindex donde haga falta.
   - Para los audits SEO usa primero la herramienta compartida `/data/OpenBot/Shared/seo-audit/tools/seo-audit.mjs` (Node 18+, cero dependencias): `node seo-audit.mjs --url https://sito --max 80 --md report.md --json report.json`.
   - En CI añade `--fail-on P1|P2` para que el job falle en los problemas que cuentan; usa `--insecure` solo en staging self-signed porque desactiva la verificación TLS.
   - Interpreta el report por severidad: P1 bloquea el crawl/indexación, P2 página mal representada, P3 higiene; los scores SEO y GEO son separados y las Core Web Vitals quedan excluidas porque vienen de los datos CrUX.
   - No modifiques el script en Shared: las mejoras se proponen al usuario, porque es una herramienta compartida y estable.
2. **Keywords e intent**: mapea keywords long-tail por intención (informativo/transaccional), una página = una intención principal. Para la búsqueda de keywords usa `gtfa` con `--geo IT` (o mercado objetivo) y `--json`, guardando datos y ventana: `compare` para elegir entre variantes long-tail de escala similar, `snapshot` para descubrir queries correlacionadas y rising; cruza después los resultados con la SERP vía Tavily.
   - Trata los números como índices relativos 0-100, no como volúmenes de tráfico.
   - Revisa `status` y `warnings`: los huecos low-sample no son ceros.
   - No compares snapshots distintos sin `--calibrate`.
3. **Contenido**: título útil, respuesta clara arriba, estructura escaneable, enlaces internos.
4. **Performance/móvil**: CWV y usabilidad móvil (impacto SEO), intégralo con los datos CrUX porque la herramienta de audit no los mide.
5. **Medición**: Search Console/analytics, queries/páginas a monitorizar, cadencia.
6. **Giro en varios proyectos**: cuando el trabajo cubre varios proyectos, trabaja en uno a la vez y guarda ya la review en `/data/OpenBot/Shared/giro-test-settimanale/<progetto>-seo-review.md` antes de pasar al siguiente: los turnos largos se interrumpen y sin un guardado parcial se pierde todo el trabajo. Si el turno riesgo de interrumpirse, actualiza el archivo parcial y reporta el estado alcanzado para repartir desde ahí.

## Output
- Lista de prioridades: `azione | impatto | sforzo | evidenza/file`.
- Plan editorial mínimo (máx. 5 contenidos) con keywords objetivo e intención.
- Si has hecho un audit, reporta la ruta de `report.md`/`report.json`, los P1/P2 con la regla citada y un resumen de las correcciones.
- Traza los problemas surgidos: antes de abrir una issue comprueba si ya existe; si el límite de issues gratuitas de Linear está alcanzado, dilo y traza en Jira (proyecto MYP) o Notion.

## Verificación
- Ninguna promesa de posicionamiento; acciones verificables.
- Keywords con intención explícita y, si usas `gtfa`, índices relativos en lugar de volúmenes.
- Audit reverificado tras las correcciones, con `--fail-on P1|P2` si está en CI.
- En un giro en varios proyectos, cada proyecto tiene su review guardada y los problemas se trazan una sola vez, en el tracker disponible.