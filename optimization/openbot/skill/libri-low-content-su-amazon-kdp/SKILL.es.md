---
name: Libros low-content en Amazon KDP
description: "Crea y valida libros low-content (planner, diarios, cuadernos) para
  publicar en Amazon KDP como pipeline: búsqueda de nichos con datos US/IT y
  herramientas gratuitas, borrador, revisión PDF/portada según las directrices
  KDP, metadatos validados SEO y gate humano antes de cada carga. Úsala cuando el
  usuario pida un producto KDP de bajo contenido o un plan para venderlo con poco
  capital."
---

# Procedimiento

## 1. Define mandato y pipeline
- Lee el registro del proyecto: presupuesto, saldo, gastos aprobados, ingresos y deadline.
- Orquesta el trabajo como pipeline: búsqueda de nichos, selección y borrador, revisión de PDF y portada, metadatos SEO, aprobación humana, carga en borrador. No saltes una fase: cada una produce un artefacto y un resultado registrado.
- Registra nichos, snapshots, libros, review, metadatos y log en las tablas `kdp_*` conforme avance la pipeline; no elimines filas existentes.
- No gastes, no te inscribas, no cargues ni publiques nada sin una aprobación explícita del usuario para esa acción única: una aprobación vale solo para esa acción.
- Si el registro no existe, créalo con el presupuesto y la deadline convenidos.

## 2. Búsqueda de nichos con datos US/IT y herramientas gratuitas
- Parte de candidatos específicos, no de un cuaderno genérico: busca un público que se reconozca en una frase, una ocasión de regalo y una compra repetible.
- Recoge datos por país, al menos US e IT: volumen de búsqueda, número de competidores en Amazon e interés de la nicho. Usa primero herramientas gratuitas y conectores ya disponibles; no actives servicios de pago sin aprobación.
- Usa el autocomplete de Amazon y de Google para la consulta principal; cuenta los resultados en Amazon; abre los 10 primeros productos y anota precio, reseñas, BSR, número de páginas y posicionamiento.
- Trata el BSR solo como estimación: conviértelo con un calculador público y declara que es una estimación, no un dato oficial de Amazon.
- Clasifica las nichos y guarda los resultados en `kdp_*`.
- Decisión: si el autocomplete no confirma la demanda en la lengua elegida, cambia lengua, mercado o nicho. No elijas una nicho solo porque la competencia es baja.
- Si Amazon bloquea el fetch, no inventes los números: haz la verificación manual o declara el dato como no verificado.

## 3. Elige mercado y posicionamiento
- Parte del marketplace donde existen autocomplete y resultados reales en la lengua del público: Amazon.com para el inglés, Amazon.it para el italiano. No asumas que el mercado con menos competencia sea el correcto.
- Escribe el título y el subtítulo con la palabra clave principal en las primeras palabras, bajo 200 caracteres, sin marcas, sin `free` ni `best` y sin todo en mayúsculas.
- Prepara 7 espacios de palabras clave de máximo 50 caracteres, sin repetir palabras ya presentes en el título; incluye variantes sin acento e intención de regalo.

## 4. Produce el manuscrito
- Define una estructura repetible: introducción, secciones principales, páginas especiales, notas y disclaimer si hay consejos médicos o financieros.
- Para un diario o planner apunta a unas 100 páginas útiles; verifica igualmente el mínimo KDP para el formato elegido.
- Genera el texto con un script o un flujo reproducible, no a mano página por página.
- Verifica con un script: número de páginas, marcadores de sección, ausencia de palabras prohibidas o claims absolutos, presencia del disclaimer.
- No pases a la revisión sin un borrador completo y su resultado registrado en `kdp_*`.

## 5. Revisión y maquetación del PDF interior
- Usa el trim acordado, en general 6x9 in.
- Aplica los márgenes KDP según el número de páginas: en el proyecto 0,7 in en horizontal y 0,6 in en vertical; añade margen de seguridad.
- Incorpora las fuentes y comprueba que cada página tenga la dimensión exacta, para 6x9: 432x648 pt.
- Verifica la página de copyright, el disclaimer y la coherencia entre texto, imágenes y metadatos del documento.
- Verifica el PDF con `pdfinfo` y `pdffonts`, y luego con el Previewer KDP antes de la carga.
- Registra la review en `kdp_*` y corrige antes de pasar a la portada.

## 6. Prepara la portada wrap
- Calcula el lomo: páginas × grosor del papel. Para papel blanco usa el valor KDP corriente y redondea por exceso. Recalcula el lomo cada vez que cambia el número de páginas.
- Añade bleed y zona de seguridad; usa 300 dpi y un perfil de color adecuado a KDP.
- Comprueba que el lomo, el ancho y el alto correspondan al interior y al formato elegido.
- Verifica área de barcode libre, safe zone, contraste, jerarquía y legibilidad en thumbnail; haz una review visual antes de considerarla definitiva.
- Genera el arte a coste cero cuando sea posible y pon el blurb en la quarta.
- Registra la review de la portada en `kdp_*`.

## 7. Prepara y valida la ficha SEO
- Fija 9,99 € o 9,99 $: bajo 9,98 la royalty baja al 50%.
- Calcula la royalty con: precio × 60% − coste de impresión, para la distribución Amazon. Verifica siempre el coste de impresión en el calculador KDP.
- Ejemplo de control: 120 páginas b/n en Italia a 9,99 € rinden unos 3,80 € netos; a 6,99 € bajan a unos 1,31 €.
- Prepara descripción, categorías, 7 palabras clave y nombre de autor. No prometas rendimientos.
- Haz validar palabras clave, categorías y apertura de la descripción por una revisión SEO; guarda la versión validada en `kdp_*`.

## 8. Pide aprobación, carga en borrador y publica
- Haz aprobar con una card explícita: nombre de autor, portada, ficha, precio y carga. Indica importe, riesgo y motivo.
- Carga solo en borrador tras la aprobación y regístrala en `kdp_*`.
- Publica solo con un sí explícito y separado: no pulses Publish sin confirmación.
- No toques cuentas ni tarjetas y no uses dinero no aprobado.
- Si falta un dato necesario, como autor, contacto, marketplace o precio, detente y pídelo: no lo inventes.

## Cómo quiere el resultado
- Responde breve, en italiano, concreto, en euros: gastado, ingresado, saldo, próximo paso.
- Si no hay nada nuevo, escribe solo `Nessuna novità, saldo X €` y, si lo hay, el producto o la idea propuesta.
- Entrega archivos locales listos y con nombres claros: interior PDF, portada, script de build y ficha KDP.
- Actualiza el registro con los números verificados y las ideas descartadas con el motivo.
- Nada de entusiasmo falso ni promesas de rendimiento.

## Cómo verificar
- Demanda confirmada por autocomplete y conteo de resultados; datos faltantes declarados como tales.
- Datos de las nichos US/IT y sus review guardadas en las tablas `kdp_*`.
- Título y subtítulo bajo 200 caracteres; 7 palabras clave dentro de 50 caracteres, sin repetir palabras del título.
- PDF interior con páginas exactas, dimensiones correctas, fuentes incorporadas, márgenes KDP, copyright y disclaimer.
- Portada con lomo calculado y dimensiones coherentes con el interior.
- Metadatos validados SEO y guardados en `kdp_*`.
- Precio 9,99 y royalty recalculada, no estimada de memoria.
- Aprobación del usuario registrada antes de cada carga o publicación; ningún upload sin gate humano.