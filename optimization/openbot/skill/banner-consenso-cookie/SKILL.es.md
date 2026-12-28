---
name: Banner de consentimiento de cookies
description: Añade o revisa un banner de consentimiento de cookies reutilizable y conforme, con rechazo fácil, categorías granulares y bloqueo de scripts antes del consentimiento. Úsala cuando un proyecto web deba gestionar cookies y tracking.
---

# Banner de consentimiento de cookies

## Objetivo
Un consentimiento de cookies fácil de usar, igual en todos los proyectos, que no cargue tracking antes de la elección.

## Requisitos mínimos
- Aceptar y rechazar al mismo nivel visual. Nada de banners que escondan el rechazo.
- Categorías separadas: necesarios, analíticos, marketing, preferencias. Los necesarios siguen siempre activos y explicados.
- Ninguna cookie no necesaria antes del consentimiento. Bloquea los scripts, no solo el banner.
- Links a la política de privacidad y la cookie policy, y una forma de reabrir las preferencias.
- Consentimiento guardado con fecha y versión, renovado tras ~6 meses o cuando cambia el texto.
- Google Consent Mode v2, si hay productos de Google : `ad_storage`, `ad_user_data`, `ad_personalization`, `analytics_storage` en `denied` por defecto, luego actualizados.
- Texto breve, en italiano claro, con el nombre del titular y por qué se usan las cookies.

## Procedimiento
1. Inventario: enumera scripts, cookies y dominios de terceros ya presentes en el proyecto.
2. Componente interno reutilizable (no un CMP externo, salvo petición): estado del consentimiento, categorías, botones, panel de preferencias, función para reabrirlo.
3. Carga cada script solo si su categoría está consentida. Un único helper `loadIfConsented(category, loader)` evita controles dispersos.
4. Guarda el consentimiento en `localStorage` con clave estable, por ejemplo `cookie-consent-v1`.
5. Aplica y verifica en mobile, teclado, screen reader y con JavaScript lento.

## Verificación
- Antes del consentimiento: ninguna cookie analítica o de marketing y ninguna petición a sus dominios.
- Rechazo: analytics y marketing siguen apagados incluso tras un reload.
- Aceptar solo analíticos: los marketing siguen apagados.
- Preferencias reabiertas y modificadas: la carga cambia sin reset.
- El banner es alcanzable y utilizable con teclado y a 390 px de ancho.