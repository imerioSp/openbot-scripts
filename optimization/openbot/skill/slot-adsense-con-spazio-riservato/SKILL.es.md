---
name: Slots AdSense con espacio reservado
description: Integra unidades AdSense manuales en un sitio estático/Astro con
  consentimiento, espacio reservado anti-CLS y posiciones no intrusivas. Úsala
  cuando añades o mueves slots publicitarios, cuando un anuncio causa layout shift
  o cuando debes verificar ads.txt, CTA y consentimiento.
example-prompt: Añade los slots AdSense a las tarjetas de oferta y a las listas, sin anuncios cerca del CTA y sin saltos de página.
---

# Slots AdSense con espacio reservado

Objetivo: insertar anuncios manuales que no muevan el layout, no empiecen antes
del consentimiento y no molesten al call to action principal.

## Antes de escribir código

1. Recoge los IDs `data-ad-slot` de las unidades (son públicos, no son secretos) y
   las posiciones decididas. Si faltan, pídelos una sola vez al usuario.
2. Elige posiciones poco intrusivas: nunca sobre el pliegue, nunca adyacentes o
   encima del CTA primario, nunca dentro de un bloque legal o un formulario.
3. Comprueba que `ads.txt` exista con la línea del publisher y que la CSP permita
   los orígenes de AdSense.

## Implementación

- Crea un componente reutilizable que renderice solo:
  `<ins class="adsbygoogle" data-ad-client=... data-ad-slot=... data-ad-format="auto" data-full-width-responsive="true">`.
  No repitas el script de AdSense en cada componente: cárgalo una vez desde el layout.
- Carga el script solo después del consentimiento y rellena los slots con
  `(adsbygoogle = window.adsbygoogle || []).push({})` una sola vez por `<ins>`
  (revisa `data-adsbygoogle-status` antes de hacer push).
- Esconde los slots mientras no haya consentimiento (p. ej. una clase en `<html>`),
  así no quedan boxes vacíos para quien ha rechazado. Si el consentimiento se revoca,
  quita la etiqueta y vuelve a esconder los slots.
- Reserva el espacio con CSS (`min-height` realista para el formato, p. ej. 280px
  desktop y 250px mobile) para evitar el layout shift (CLS).
- En las listas inserta el anuncio después de N cards (p. ej. la sexta); si la lista
  es más corta, después de la última card, para que nunca termine fuera de lugar.
  En páginas muy cortas evalúa el espacio al final.

## Verificación

- `lint`, test y `build` en verde.
- Busca los IDs de los slots en el output generado para confirmar que aparezcan solo
  donde se espera.
- Comprueba que ningún anuncio esté cerca del CTA y que el box reservado no genere
  saltos visibles.
- Reporta los ficheros tocados y el resultado; ningún deploy sin un OK explícito.

## Límites

- No gestiones el consentimiento publicitario, que corresponde a la CMP del usuario.
- Con Auto ads aún activo, los anuncios pueden aparecer fuera de los slots:
  señala limitarlo desde el panel de AdSense.
