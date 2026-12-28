---
name: revisione-testi-legali
description: Relee borradores y páginas legales (privacidad, cookies, términos, contactos, disclaimer) de un sitio o producto digital, enumera los problemas por gravedad, propone el texto correcto listo para pegar y separa lo que debe confirmarse por el titular o por un abogado.
---

# Revisión de textos legales (no es asesoramiento jurídico)

## Objetivo
Dar una revisión concreta de un texto legal: qué falta, qué es arriesgado o incoherente, qué reescribir.

## Procedimiento
1. **Perímetro**: lee el texto o los archivos indicados y reconstruye lo que hace el producto (datos recogidos, cookies/analytics, pagos, menores, cuentas, subida de contenidos de terceros). Cuando hay código o config, compara el texto con el comportamiento real (tags, scripts, banners, storage, cookies efectivos).
2. **Comparación con los hechos conocidos**: titular, dirección, P.IVA, dominio, contactos, providers, fechas. Nunca inventes estos datos: si faltan, escribe `[A CONFIRMAR]`.
3. **Control por documento**:
   - privacidad: base jurídica, finalidad, conservación, destinatarios/transferencias fuera del EEE, derechos, contactos, prueba del consentimiento (art. 7 RGPD, p. ej. log de servidor y no solo la elección en el navegador).
   - cookies/consentimiento: categorías reales, consentimiento antes de los scripts, rechazo tan fácil como la aceptación, enlace «Gestionar consentimiento», señales (p. ej. Consent Mode) negadas por defecto, coherencia texto-código (¿sin consentimiento el tag se carga o no?).
   - términos: edad mínima, uso aceptable, contenidos de usuario, responsabilidad, desistimiento si consumidor.
   - disclaimer: límites del servicio (p. ej. resultado no garantizado).
   - contactos/datos societarios donde se requiera.
4. **Fuentes normativas**: para una norma o una sentencia usa gov-it-legal-mcp (Normattiva, TAR/CdS) y cita artículo y enlace; recuerda que el texto MCP no es oficial y debe verificarse en la Gazzetta Ufficiale o el portal GA.
5. **Clasifica** cada problema como **bloqueante**, **alto**, **medio**, **bajo**, con el porqué en una línea.
6. **Corrección**: para cada punto escribe el texto sugerido listo para pegar.
7. **Cierre**: lista `a confirmar con el titular/abogado` y, si se pide, comenta los vacíos en las issues Jira sin cambiar su estado ni su asignatario.

## Controles rápidos que evitan errores frecuentes
- El texto dice lo mismo que el código (carga de scripts, duración de conservación, opciones de consentimiento).
- Nombres de normas correctos (p. ej. directiva ePrivacy, no «eIDeA»); fechas y tiempos verbales coherentes; nada de duplicados.
- Para AdSense/anuncios en EEE/UK: verificar el requisito de Google de CMP certificada cuando se usa un banner propio.
- Ningún dato personal ni secreto en los textos de ejemplo.

## Salida
1. Resumen en 2-3 líneas con el número de bloqueantes.
2. Lista por gravedad: `[gravedad] problema → corrección sugerida`.
3. Textos listos para pegar.
4. A confirmar.

## Verificación
- Ningún dato inventado; cada placeholder está marcado.
- Cada problema tiene una corrección al menos esbozada.
- Queda claro que no es un parecer jurídico y cuándo hace falta un abogado o un asesor fiscal.
