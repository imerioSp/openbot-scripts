---
name: Verificación de enlaces de promociones
description: "Verifica los enlaces de promociones y regalos abriendo realmente la
  página: confirma que la oferta exista, descarta páginas genéricas o no pertinentes y
  marca como no verificadas las bloqueadas. Úsala antes de guardar cualquier candidato."
---

# Verificación de enlaces de promociones

## Procedimiento
1. Partir del candidato con URL, marca, título y tipo obtenidos de la búsqueda.
2. Canonicalizar la URL (quitar parámetros de tracking y fragmentos) y usarla como clave de deduplicación.
3. Abrir la URL con una petición HTTP real a la página: no confíes solo en el snippet de búsqueda, porque el snippet puede describir una oferta caducada o distinta de la publicada.
4. Hacer una petición por dominio cada vez, con pausa de 2-5 segundos, y respetar robots.txt.
5. Seguir los redirects y anotar el status final y la URL final.
6. Interpretar el status: 200 → continuar; 404/410 → descartar; 429, captcha, bloqueo o timeout → no saltarse el bloqueo, marcar `source_unverified` con `confidence` low o descartar, y señalar el bloqueo.
7. Comprobar la URL final: debe ser la página de la promo, no la homepage, el login, el área de cuenta ni una página genérica de categoría.
8. Leer el contenido de la página: verifica que la oferta exista de verdad (producto, precio o gratuidad, condiciones, envío, caducidad, utilizable desde Italia). Un 200 con « non trovato » o contenido no pertinente es un soft-404: descartar.
9. Si la promo está presente y es válida, construir el record Offer + CashbackDetails (`cashback_details` anidado) usando solo los datos leídos en la página.
10. Campo no verificable → `null` + `confidence` low; nunca inventes datos, precios ni enlaces. `notes_flags` admitidos: `price_to_verify`, `manual_review`, `shipping_risk_low`, `source_unverified`, `trial_renewal`.
11. Antes de guardar, busca en el DB compartido OpenBot el mismo `source_id`, la URL canónica o marca+título+tipo; si existe, salta, o actualiza solo con mejores datos verificados, para que una segunda run no cree duplicados.
12. Guarda en la tabla il progetto de candidatos si existe, si no crea solo `progetto_candidates` con los campos del record más `candidate_id`, `source_id`, `run_id`, `saved_at`. No modifiques ni borres otras tablas.
13. No rellenes los campos asignados por el batch: `id`, `slug`, `status`, `published_at`, `archived_at`, `created_at`, `updated_at`.
14. No escribas `data/offers.json`, no publiques ni modifiques el sitio.

## Exclusiones
- Descarta concursos y sorteos, cashback por debajo del 100%, descuentos y cupones, ofertas caducadas o no utilizables desde Italia, y duplicados.
- Si provider, búsqueda, browser o DB faltan o están en error, no guardes resultados parciales: señala y para.
- Ninguna compra, inscripción, pago o envío de formularios; ningún dato personal.

## Resultado esperado
- Solo candidatos verificados guardados en el DB; cada descarte con URL y motivo.
- Informe en el chat en italiano, seco, máximo 15 líneas: fecha, provider usado, peticiones HTTP y búsquedas web respecto al budget, encontrados/válidos/duplicados/descartados/errores, físicos/digitales/cashback 100%, tabla y `run_id`, bloqueos. Si no encuentras nada, una línea con 0 ofertas y el motivo.

## Verificación
- Cada record guardado tiene URL final 200, página de la promo y oferta realmente presente.
- Ningún campo rellenado sin haber sido leído; los no verificables son `null` con confidence low.
- Una segunda run el mismo día produce cero duplicados.
- El informe refleja el budget realmente usado y cada bloqueo encontrado.
