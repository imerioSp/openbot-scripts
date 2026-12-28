---
name: dominio-cloudflare-pages
description: Conecta un dominio a un sitio en Cloudflare Pages o Workers (DNS en Cloudflare, redirección www, TLS/SSL) y verifica que todo funciona. Úsalo cuando un dominio deba configurarse o migrarse a Cloudflare, cuando el TLS o las redirecciones den problemas, o antes de declarar un sitio en línea.
---

# Dominio Cloudflare + Pages

## Objetivo
Un dominio que abre el sitio en Cloudflare, con DNS correcto, un solo host canónico (apex o www), HTTPS forzado y TLS estricto, demostrado con comandos reales.

## Antes de tocar nada
1. Pregunta (o averigua de los datos ya dados): el dominio, dónde está registrado (registrar), dónde están ahora los DNS, y cuál es el sitio de destino (proyecto Pages o Worker).
2. Verifica el estado real, no el contado:
   - `dig +short NS esempio.com` (quién gestiona los DNS ahora)
   - `dig +short A esempio.com` y `dig +short CNAME www.esempio.com`
   - `curl -sI https://esempio.com | head -5`
3. No cambies los DNS de un dominio que el usuario no ha nombrado. No toques los registros MX/email (correo entrante) sin preguntar.
4. Si un registro es ambiguo o ya hay otro servicio (email, otro sitio), pregunta antes de sobrescribir.

## Procedimiento
1. **Añade el sitio en Cloudflare**: dashboard → Add a site → dominio → plan Free. Cloudflare muestra dos nameservers (`xxx.ns.cloudflare.com`, `yyy.ns.cloudflare.com`).
2. **Cambia los nameservers en el registrar** (IONOS, GoDaddy, etc.): sustituye los actuales por los dos de Cloudflare. La propagación puede tardar de pocos minutos a 24 horas; verifica con `dig +short NS ejemplo.com` hasta que aparezcan los de Cloudflare. A partir de ese momento los registros se gestionan solo en Cloudflare, no desde el registrar.
3. **Crea los registros DNS** en Cloudflare:
   - Proyecto Pages: `CNAME @ → <progetto>.pages.dev` (el apex usa el CNAME flattening, así que vale) y `CNAME www → <progetto>.pages.dev`, ambos proxied (nube naranja).
   - Worker con dominio personalizado: añade el dominio en la configuración del Worker y deja que él cree los registros.
   - Si el hosting da direcciones IP fijas, usa registros `A`/`AAAA` en vez del CNAME.
   - Sin duplicar: un solo registro por nombre de host.
4. **Elige el host canónico** (apex o www) y redirige el otro con una regla Redirect 301:
   - Reglas → Redirect Rules: de `www.esempio.com/*` a `https://esempio.com/$1` (o al revés), 301 permanente.
   - Mantén el registro DNS del www (proxied), si no la redirección no arranca.
5. **Asegura el TLS** en SSL/TLS:
   - Encryption mode: **Full (strict)** (no Flexible: causa bucles de redirección).
   - Always Use HTTPS: **on**.
   - Minimum TLS: **1.2** (1.3 si el sitio no usa clientes antiguos).
   - Automatic HTTPS Rewrites: on.
   - HSTS solo si el sitio está listo (difícil de revertir).
6. **Verifica con evidencias** antes de decir «en línea»:
   - `dig +short NS ejemplo.com` → nameservers de Cloudflare
   - `curl -sI http://esempio.com | head -3` → 301 hacia https
   - `curl -sI https://esempio.com | head -5` → 200 y cabeceras de Cloudflare
   - `curl -sI https://www.esempio.com | head -3` → 301 hacia el host canónico
   - `openssl s_client -connect esempio.com:443 -servername esempio.com </dev/null 2>/dev/null | openssl x509 -noout -dates -subject` → certificado válido
   - Abre la página y comprueba que no haya contenido mixto (imágenes/scripts http).
7. **Reporta**: dominio, nameservers, registros creados, host canónico, modo TLS, resultado de los comandos. Si algo no está verificado, dilo.

## Errores típicos y causa
- **NXDOMAIN / sitio no encontrado**: nameservers aún no propagados o registro faltante.
- **522 / 521**: Cloudflare alcanza el hosting pero el origen no responde: comprueba el proyecto Pages o la IP.
- **525 / 526**: certificado de origen no válido: Full (strict) exige un certificado válido en el origen; usa Full solo si no hay alternativa.
- **Bucle de redirección**: modo Flexible con el origen que fuerza https, o redirección que apunta a sí misma.
- **www inaccesible**: falta el registro para www o no está proxied.
- **Email desaparecido**: has sobrescrito los registros MX: restáuralos de inmediato.

## Reglas
- Un solo cambio a la vez en los DNS, verificado antes del siguiente.
- Nunca credenciales o tokens en el chat ni en comandos compartidos.
- «Hecho» solo con los comandos de verificación ejecutados y su resultado.
