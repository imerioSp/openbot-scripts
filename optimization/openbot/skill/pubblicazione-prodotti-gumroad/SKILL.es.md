---
name: Publicación de productos Gumroad
description: "Publica y actualiza productos digitales en Gumroad: creación del producto vía API, portada, moneda EUR, códigos de descuento, páginas multilingüe, optimización SEO y reanudación tras el límite diario. Úsala cuando un producto digital deba ponerse en línea en Gumroad o cuando una ficha existente deba mejorarse."
---

## Procedimiento

1. **Prepara los materiales**: archivo del producto, portada 16:9 (mínimo 1280x720, mejor 1920x1080, PNG/JPEG bajo 50 MB) y miniatura cuadrada 600x600 aparte. Texto grande, máximo 3 elementos, legible en miniatura. En los archivos Excel de los productos usa la coma como separador de argumentos en las fórmulas (ej. `=SOMMA(A1:A10)`), no el punto y coma: es la sintaxis estándar de Excel y algunas versiones de la hoja no calculan las fórmulas con punto y coma.
2. **Genera la portada** con `tools.generate_image` y el modelo `gemini-nano-banana-3` (0 créditos OpenBot). Evita los gateway de consumo porque cobran créditos por cada imagen. Verifica con OCR que el texto sea correcto antes de subirla: un título equivocado en la portada se ve de inmediato en el escaparate.
3. **Crea el producto vía API** de Gumroad: nombre, precio, descripción, archivos. Configura la moneda del producto en **EUR**, si no el JSON-LD declara USD y los motores de búsqueda muestran un precio distinto del real.
4. **Sube archivos y portada vía API**, luego verifica que estén enganchados. La miniatura cuadrada se configura solo desde el dashboard: señálala como paso manual, porque la API no la expone.
5. **Crea los códigos de descuento vía API** (porcentaje, ventana de validez, límite de uso) y declara las condiciones en el texto. Una aprobación del usuario vale solo para esa acción: pídelo de nuevo antes de gastar, inscribir o publicar.
6. **Publica** y recupera el enlace `/l/<permalink>`. Verifica la página en solo lectura: título, meta description, `og:image:alt`, `Offer` en el JSON-LD, canonical.
7. **Multilingüe**: publica una página por idioma solo si el título, la descripción y los archivos están traducidos; si no, evita fichas casi idénticas, que resultan duplicadas y no se posicionan.
8. **Optimiza la ficha**: keyword principal al inicio del título (unos 60 caracteres visibles en Google), primeros 160 caracteres como meta description, secciones con keyword, FAQ, tags específicos, nombre de archivo de imagen descriptivo. Mantén la sección «Lo que no es» abajo, porque es confianza y no SEO.
9. **Comunicaciones a clientes (solo borrador)**: si hace falta, prepara en Brevo vía Composio borradores de emails, contactos o newsletters de producto (recibos, avisos, novedades). No envíes emails, campañas ni SMS sin OK explícito del usuario.

## Límite diario y reanudación

Gumroad limita los productos nuevos por cuenta en un día. Antes de un lote:
1. Cuenta los productos ya publicados hoy y cuántos quedan.
2. Publica solo hasta el límite. No fuerces con cuentas distintas o duplicados.
3. Escribe la cola en `gumroad-coda.md` en el workspace: nombre, archivo, precio, idioma, estado, motivo.
4. Al reanudar lee la cola, verifica en Gumroad qué productos existen ya (por nombre y permalink) y continúa solo con los que faltan. No recrees un producto ya publicado.
5. Reporta: publicados, restantes en cola, próximo horario útil.

## Cómo quiere el resultado

- Enlace directo del producto, precio en EUR, adjuntos, promo activa con condiciones.
- Ningún gasto no aprobado; reporta por euro: gastado, cobrado, saldo y próximo paso.
- Nada de promesas de rendimiento: solo números verificados.

## Verificación

- Abre la página: precio y moneda correctos, portada visible, archivos descargables, código de descuento aplicable.
- Abre los archivos Excel adjuntos y comprueba que las fórmulas se calculen: separador de argumentos con la coma.
- Comprueba que el `Offer` del JSON-LD esté en EUR y que canonical y `og:url` apunten al permalink correcto.
- Comprueba el recorte de la portada en miniatura.
- Comprueba que cada producto de la cola tenga un estado y que ningún producto se haya creado dos veces.