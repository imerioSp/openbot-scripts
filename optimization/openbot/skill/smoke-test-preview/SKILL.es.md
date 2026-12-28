---
name: Smoke test preview
description: Ejecuta un smoke test reutilizable sobre una preview o un sitio recién
  deployado (HTTP, redirects, assets, consola, móvil con WebKit real para iPhone).
  Úsala antes de un merge o después de un deploy cuando necesitas una verificación
  rápida y repetible.
---

# Smoke test preview

## Input
La URL de la preview o del sitio. Si no se indica, usa la del deploy más reciente.

## Script
1. Reutiliza los scripts de smoke ya presentes en el repo; si faltan, escríbelos en
   `scripts/` del repo, no en ficheros temporales, para que los controles sigan siendo
   repetibles en CI.
2. Revisa los scripts antes de ejecutarlos:
   - normaliza las URLs del sitemap con y sin slash final, porque una de las dos formas
     puede responder 404;
   - trata catálogo vacío o corrupto como resultado válido, porque el crash oculta el
     estado real;
   - restaura exactamente los datos de prueba (backup antes, restauración después),
     porque la preview comparte los datos;
   - no uses rutas temporales fijas, porque ejecuciones solapadas se sobrescriben entre sí.
3. Prueba los scripts en la preview y corrige solo los scripts, no el producto.
4. Documenta los comandos en el README y commitea los scripts en el repo para la CI.

## Controles HTTP
1. Status de las páginas clave: home, login, una página interna, sitemap.xml, robots.txt.
2. Ningún redirect inesperado; sigue la cadena y anota cada salto.
3. Assets principales: CSS, JS, imágenes y fuentes responden 200 y del mismo entorno.
4. Headers esenciales: content-type, cache, seguridad básica. Señala mixed content.
5. Ningún 5xx y ningún 404 en las URLs presentes en el sitemap.

## Controles de navegador
1. Abre la preview con `openbot_browser` y toma un snapshot.
2. Consola: errores y warnings nuevos. Network: peticiones fallidas o bloqueadas.
3. Prueba el flujo principal en solo lectura: home, navegación, búsqueda, formulario sin envío.
4. Viewport móvil 390x844: menú, texto y CTA siguen usables; screenshot.
5. Para los controles móviles en iPhone usa el motor WebKit real con el wrapper
   `pw-webkit`, no la emulación en Chromium, porque solo WebKit reproduce el motor de
   Safari; considera el resultado Chromium solo como indicativo.
6. Si WebKit no arranca, ejecuta `sh /data/tools/playwright/fix-webkit-libs.sh`
   (idempotente) y verifica que una página `https` cargue: el TLS requiere los symlinks
   `libcrypto`/`libssl` desde `pwlibs`. No declares un navegador «no disponible» sin
   haberlo verificado de verdad.
7. No pagues, no envíes, no borres y no modifiques datos reales.

## Output
Una tabla breve: `check | resultado PASS/FAIL/BLOCKED | evidencia`.
Cierra con: qué bloquea el merge o el deploy, qué es solo un warning y el paso siguiente.
Si todo pasa, una línea: `Smoke test PASS en <URL> a las <hora>`.

## Verificación
- Cada FAIL tiene URL, pasos para reproducirlo y screenshot o línea de log.
- Los BLOCKED dicen qué falta (acceso, entorno, dato).
- No declares PASS sin haber abierto realmente la página.
- Para los controles iPhone adjunta el screenshot producido por `pw-webkit` e indica la
  versión del motor WebKit usada.
