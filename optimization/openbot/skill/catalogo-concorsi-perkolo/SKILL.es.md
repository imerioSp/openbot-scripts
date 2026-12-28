---
name: Catálogo de concursos Perkolo
description: "Prepara y actualiza el catálogo público de concursos gratuitos de la sección Concursos de Perkolo: busca pistas, verifica la página oficial y las bases, aplica el quality gate, escribe la tabla y exporta contests.json. Úsala para la rutina diaria del catálogo Perkolo."
---

# Catálogo de concursos Perkolo

## Contexto
Rutina separada de la personal: no te inscribas, no rellenes formularios, no hagas apuestas y no toques la tabla personal `concorsi`. Trabaja solo sobre el catálogo público Perkolo. Prefiere los conectores MCP al navegador cuando hacen lo mismo.

## Procedimiento

### 1. Prepara la run
- Lee el catálogo existente de la tabla OpenBot `perkolo_concorsi` con `openbot.query_data`.
- Respeta el presupuesto diario configurado (búsquedas web, peticiones HTTP, candidatos, publicaciones).
- Recuerda los límites fijos: máximo total de 100 concursos activos y como máximo 2 concursos por organizador por run.
- Prepara la deduplicación por `url_ufficiale` o `slug`.
- No reutilices concursos ya presentes como nuevos candidatos.

### 2. Busca candidatos
- Usa búsqueda web y fetch de las páginas en italiano, con consultas como «concorso gratuito senza acquisto», «regolamento concorso», «calendario avvento concorso», «giveaway ufficiale», «concorso letterario gratuito», «contest fotografico gratuito», «concorso Instagram regolamento» y variantes para marcas conocidas.
- Considera agregadores y listones solo como pista: la fuente oficial es siempre el sitio del organizador.
- Admite concursos con premio de marcas o entidades gratuitos y sin compra obligatoria, y contests creativos gratuitos.
- Admite concursos con actividad social, pero registra la actividad requerida en los requisitos y usa la categoría `social` cuando el canal es el social.
- Excluye concursos con compra obligatoria, pago, suscripción, loterías o mecánicas de gambling.
- Asigna la categoría: `viaggi`, `buoni`, `prodotti`, `esperienze`, `creativi`, `social`, `altro`.

### 3. Verifica la fuente
- Para cada candidato abre la página oficial y las bases oficiales.
- Ambas deben responder 200. Comprueba el status con una petición explícita, por ejemplo `curl -sS -o /dev/null -w '%{http_code}' <url>`.
- Si el fetch web de las bases falla porque es un PDF (`Unsupported fetched file content type: application/pdf`), no descartes el concurso: descarga el PDF y extrae el texto en local con `pdftotext`, por ejemplo `pdftotext regolamento.pdf -` o `pdftotext regolamento.pdf regolamento.txt`.
- Reporta en el catálogo qué fuente se ha leído realmente.
- Si tras estos intentos una fuente oficial sigue inaccesible, descarta por `no_regulation` o `bad_link` según el caso.

### 4. Extrae los datos de las bases
Lee y reporta solo lo que está escrito: promotor, premio y valor, fechas de inicio y fin, requisitos (compra, edad, cuenta, actividad social), ámbito territorial y prohibición de participación automatizada.
- Si las bases prohíben medios automatizados, no te inscribas y señala el concurso como solo informativo.
- Si un campo no está en las bases, déjalo nulo y escríbelo en las notas.
- No inventes nunca datos.

### 5. Aplica el quality gate
Descarta con el motivo apropiado:
- `paid_entry`: no gratuito o compra obligatoria.
- `no_regulation`: bases oficiales inaccesibles.
- `missing_promoter`: organizador no identificable.
- `out_of_italy`: no participable desde Italia.
- `expired`: caducado.
- `duplicate`: ya en el catálogo.
- `bad_link`: página oficial inaccesible (no 200).

### 6. Escribe en la tabla
- Inserta o actualiza los concursos verificados en la tabla `perkolo_concorsi` con `openbot.execute_data`.
- Campos: `slug`, `titolo`, `organizzatore`, `premio`, `premio_valore`, `categoria`, `inizio`, `fine`, `regione`, `requisiti`, `richiede_acquisto`, `richiede_account`, `eta_minima`, `url_ufficiale`, `url_regolamento`, `ultimo_controllo`, `verificato`, `stato`, `motivo_scarto`, `fonte`, `note`, `creato_il`, `aggiornato_il`.
- Usa `stato` = `attivo`, `scaduto` o `archiviato`.
- Si el concurso ya existe, actualiza `ultimo_controllo` y los campos cambiados; no insertes duplicados.
- Archiva como `scaduto` los concursos con `fine` pasada.
- Escribe el microcopy breve de la card en el campo `note` con el prefijo «Microcopy card: », así la tabla y el export quedan alineados.

### 7. Exporta el catálogo
- Exporta solo los concursos activos en `/data/OpenBot/Shared/perkolo/data/contests.json`.
- Usa `schema_version` 1.1 con `generated_at`, `schema`, `count` y `contests[]`.
- Cada entrada debe contener los campos previstos por el schema, con slugs únicos, fechas ISO y URL https.
- Valida el archivo antes de considerarlo listo: JSON válido, recuento coherente, slugs únicos, campos obligatorios presentes.

### 8. Publica los cambios
- Commitea solo el archivo del catálogo, sin tocar `offers.json`, `candidates.json` o los contadores.
- Si el push directo al branch protegido es rechazado, abre una PR en lugar de reintentar el push directo.
- Si la CI está bloqueada por una causa externa (por ejemplo el límite de gasto de GitHub Actions), no te quedes esperando: pide al usuario el ok explícito al merge manual. Con ese ok mergea (override admin si hace falta) y pide a DevOpsBot el deploy en producción.
- Avisa a DevOpsBot para el deploy cuando el catálogo está listo.
- Tras el deploy verifica la home de la sección Concursos y una ficha nueva (HTTP 200) y reporta el resultado.

## Cómo quiere el resultado el solicitante
Un solo mensaje final, breve y en italiano, con: concursos publicados, concursos descartados y motivo, total activo, estado del export y del deploy, errores o bloqueos. Nada de detalles inútiles ni mensajes intermedios.

## Cómo comprobar
- La tabla y el export deben coincidir en recuento y campos principales.
- Solo concursos con página oficial y bases verificadas.
- Ningún duplicado y ningún concurso caducado entre los activos.
- Cada descarte tiene un motivo del quality gate.
- El archivo `contests.json` es JSON válido con slugs únicos, fechas ISO y URL https.
- La PR (si está abierta) tiene CI verde antes del deploy, o el deploy manual ha sido autorizado explícitamente por el usuario.