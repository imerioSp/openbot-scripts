---
name: Integración de mercadillos en la base de datos
description: "Integrar en la base MercatinoVintage una lista de mercadillos
  recibidos: comprueba si ya están presentes, compara los registros guardados,
  verifica los nuevos en fuentes primarias, geocodifica las coordenadas con
  Nominatim y escribe registros esquema v2 con entrada en el CHANGELOG. Úsala
  cuando llegan mercadillos para añadir o verificar."
---

# Integración de mercadillos en la base de datos

## Procedimiento

1. **Normaliza la entrada.** Reúne los mercadillos de la lista (JSON adjunto o texto) en una lista de candidatos con nombre, municipio, fechas, horarios y fuente declarada. No confíes en los campos de estado: son declaraciones del remitente, no verificaciones.

2. **Busca primero cada uno en la base.** Para cada candidato busca en `record/mv-*.json` por nombre, luego por municipio, luego por id. Muchos ya están presentes: prueba también variantes del nombre (con y sin artículo, nombre comercial distinto).
   - Regla: la búsqueda por nombre exacto por sí sola no basta, porque el mismo evento se guarda con otro nombre → amplía a municipio y slug. El `id` dentro del archivo puede diferir del nombre del archivo: compara el campo `id`, no solo el nombre del archivo.

3. **Compara con el registro guardado.** Abre el registro encontrado y compara `stato_verifica`, fechas, horarios y fuente con lo recibido. Clasifica cada candidato: ya presente y coherente, presente con discrepancia, nuevo.
   - Regla: nunca degrades un registro confirmado porque un adjunto lo da no confirmado → el registro guardado con fuente primaria vale más que el adjunto; anota el conflicto y deja el estado invariado.
   - Regla: si un horario diverge entre fuentes, señala la discrepancia y usa `da_riconfermare`, sin elegir en silencio.

4. **Verifica los nuevos en fuente primaria.** Busca la página del Municipio, de la Pro Loco o del organizador. Con solo redes sociales o agregadores el registro queda `non_confermato` y no es publicable. Si el sitio bloquea, va en error o es inalcanzable, anótalo y pasa sin evitar bloqueos o captcha.

5. **Verificación por tres vías.** En una página primaria deben coincidir fecha, lugar y horario. Si una de las tres falta o diverge, pon `da_riconfermare` y escribe en las notas qué no cuadra.

6. **Evalúa las excepciones.** Excluye con motivación ediciones pasadas, ferias suspendidas, tiendas fijas y mercadillos estacionales sin calendario. Para las ferias de varios días reporta el intervalo y horarios diferenciados si están publicados.

7. **Escribe o actualiza el registro.** Usa el esquema v2 y el nombre de archivo `mv-<PROVINCIA>-<istat_comune>-<slug>.json`. Lee primero el archivo existente completo.
   - Regla: la modificación por sustitución de cadena falla si el texto viejo no corresponde exactamente, espacios e indentación incluidos → lee el contenido real o reescribe el JSON completo y validarlo.

8. **Geocodifica las coordenadas cuando la integración las requiere.** Prueba primero el script en 20 registros y comprueba el resultado, luego lanza el giro completo.
   - Regla: respeta el rate limit de Nominatim, 1,1 s entre peticiones, con User-Agent identificable → las peticiones más rápidas se bloquean.
   - Regla: clasifica cada resultado por precisión: zona o dirección (lugar, calle, plaza) o centroide del municipio. El centroide indica el municipio, no el lugar del mercadillo.
   - Regla: antes de usar un resultado de zona compruébalo: el nombre del municipio debe aparecer en el resultado, la distancia desde el centro del municipio debe ser plausible y, en duda, una consulta inversa debe mostrar el mismo lugar. Un topónimo ambiguo (varias plazas con el mismo nombre) sin confirmación se descarta.
   - Regla: integra en los registros solo las coordenadas de zona o dirección, y solo tras la elección del usuario; nunca solo el centroide, salvo elección explícita. Cada `geo` tiene `fonte`, `verificato_il` y una entrada en `storia`, así es anulable registro por registro.
   - Guarda el export geocodificado en `/data/OpenBot/Shared/MercatinoVintage-raccolta/export/` y reporta las contagens: geocodificados, ya presentes, no encontrados, integrados, descartados con motivo.

9. **Actualiza el CHANGELOG.** Una entrada por registro nuevo o modificado: archivo, qué cambió, fuente usada.

10. **No hagas deploy ni publiques.** Escribe solo en el workspace del proyecto, nunca en el sitio.

11. **Cierra con la tabla.** Tabla `Nel db?` con una fila por cada mercadillo recibido: mercadillo, sí/no, id o `nuovo`, detalle (estado, fechas, horarios, discrepancias). Debajo, síntesis numérica y lista de los nuevos integrados.

## Cómo quiere el resultado

- Primera fila: cuántos ya están en la base y cuántos son nuevos.
- Tabla `Nel db?` completa para todos los candidatos, también los excluidos.
- Para los nuevos: registro esquema v2 válido y entrada en el CHANGELOG, con fuente primaria y `verificato_il`.
- Coordenadas: en los registros solo las precisas (zona o dirección); el export geocodificado completo queda en `/data/OpenBot/Shared/MercatinoVintage-raccolta/export/` con las contagens de geocodificados, ya presentes y no encontrados.
- Tono sintético, en italiano, con los estados entre backticks.
- Una verificación en sola lectura no escribe archivos; si el usuario pide añadir, escribe el registro y el CHANGELOG.

## Control

- Cada registro nuevo valida el esquema v2.
- Cada registro `confermato` tiene fuente URL primaria, `verificato_da` y `verificato_il`.
- Ningún registro ya confirmado fue degradado.
- Cada registro con coordenadas tiene una posición precisa (zona o dirección, verificada), no un centroide del municipio, salvo elección explícita del usuario; cada `geo` tiene `fonte` y `verificato_il`.
- El export geocodificado está en la carpeta compartida y las contagens se reportan.
- Cada candidato aparece en la tabla, con resultado y motivo.
- Ningún archivo existente fue sobrescrito sin comparación.
- CHANGELOG actualizado y ningún deploy ejecutado.