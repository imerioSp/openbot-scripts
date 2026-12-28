---
name: Descubrimiento de regalos Perkolo
description: "Ejecuta el descubrimiento diario de regalos, promociones y cashback 100 % utilizables desde Italia para Perkolo: fuentes oficiales, verificación de los enlaces, deduplicación y guardado de los únicos candidatos verificados en la tabla perkolo_candidates. Úsalo para la rutina diaria de búsqueda de regalos o cuando llegue una solicitud de encontrar nuevos."
---

# Descubrimiento de regalos Perkolo

## Resultado esperado
Solo candidatos verificados guardados en `perkolo_candidates` (DB compartida de OpenBot), un informe conciso en italiano de máximo 15 líneas, ninguna publicación.

## Procedimiento
1. Lee el contrato del registro: `/data/OpenBot/Shared/omaggi-promo-suite/prompt-ricerca-omaggi-v1.md` (Offer + CashbackDetails con `cashback_details` anidado).
2. Cuenta las peticiones: presupuesto típico de 15 búsquedas web y 60 peticiones HTTP, máximo 15 candidatos y 6 guardados por run. Una petición por dominio a la vez, pausa de 2-5 s, respeta robots.txt.
3. Busca en las últimas 24 h: promos, regalos, obsequios y cashback 100 % («Provami Gratis») a coste 0 € o con solo gastos de envío, en todos los sectores (beauty-salud, food-beverage, casa-mascotas, foto-impresión-gadgets, tech-software-licencias, gaming, libros-ebook-streaming).
4. Parte de las fuentes oficiales de la marca o del distribuidor. Fuentes de software que suelen funcionar: Giveaway of the Day, SharewareOnSale, Vovsoft, Ashampoo, WonderFox, Leawo, AOMEI, iBoysoft, MobiKin, AnyViewer.
5. Abre cada enlace con una petición real (`curl -L` o `trafilatura -u <url>`), no confíes en el snippet: sigue los redirecciones y anota el status y la URL final.
6. Status: 200 → comprueba el contenido; 404/410 → descarta; 429, captcha, 403, bloqueo o timeout → no esquives, marca `source_unverified` con confidence low o descarta y señala.
7. URL final pertinente: debe ser la página de la promo, no la homepage, el login, el área de cuenta ni una categoría. Un 200 con «no encontrado», «expired» o contenido no pertinente es un soft-404: descarta.
8. Verifica de verdad la oferta: producto, precio o gratuidad, condiciones, envío, caducidad, utilizabilidad desde Italia. Campo no verificable → `null` + confidence low; nunca inventes datos, precios ni enlaces.
9. Deduplica antes de guardar: `source_id`, URL canónica (sin parámetros de tracking ni fragmento) y marca+título+tipo, tanto dentro del run como contra la DB. Un segundo run el mismo día debe producir cero duplicados.
10. Guarda en la tabla Perkolo de candidatos si existe, si no en `perkolo_candidates`, con los campos del registro más `candidate_id`, `source_id`, `run_id`, `saved_at`. No modifiques otras tablas. No establezcas los campos del batch: `id`, `slug`, `status`, `published_at`, `archived_at`, `created_at`, `updated_at`.
11. No escribas `data/offers.json`, no publiques, no modifiques el sitio. Si el catálogo activo ha cambiado, pide el despliegue a DevOpsBot y cierra.
12. Guarda un archivo de apoyo `candidates-YYYY-MM-DD.json` en el workspace y el informe en el chat.

## Exclusiones
- Concursos y sorteos, cashback por debajo del 100 %, descuentos y cupones, ofertas caducadas o no utilizables desde Italia, duplicados.
- Ninguna compra, suscripción, pago o envío de formularios; ningún dato personal.
- Si el provider, la búsqueda, el navegador o la DB faltan o están en error, no guardes resultados parciales: señala y detente.

## Bloqueos conocidos (para reverificar, pueden cambiar)
- `omaggiomania.com` y `gratisemeglio.it`: a menudo inaccesibles (timeout).
- `scontify`: 520. `Opinagora`, `YSL`, `Epic Games`, `games.gg`: 403.
- Algunos agregadores linkean la homepage en lugar de la promo: en ese caso descarta o marca `source_unverified`.

## Informe (máximo 15 líneas)
Fecha, provider usado, peticiones HTTP y búsquedas web respecto al presupuesto, encontrados/válidos/duplicados/descartados/errores, físicos/digitales/cashback 100 %, tabla y `run_id`, ofertas guardadas en una línea cada una, descartes importantes con URL y motivo, bloqueos. Si no encuentras nada: una línea con 0 ofertas y el motivo.

## Verificación
- Cada registro guardado tiene URL final 200, la página de la promo y la oferta presente.
- Ningún campo rellenado sin haber sido leído.
- Un segundo run el mismo día no crea duplicados.
- El informe indica el presupuesto real y cada bloqueo encontrado.
