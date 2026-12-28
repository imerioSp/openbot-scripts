---
name: Ricerca offerte AI free
description: "Busca periódicamente promociones, free tiers y códigos para modelos AI (razonamiento, coding, vídeo, imágenes) en fuentes oficiales, Reddit y conectores MCP, verifica los precios y evalúa si actualizar los providers de los agentes. Úsala cuando debas ejecutar la rutina de búsqueda de ofertas o sustituir un modelo en error."
---

# Procedimiento

1. **Define la búsqueda.** Busca ofertas activas para modelos AI gratuitos útiles para agentes (razonamiento, coding, visión, imágenes, vídeo) en fuentes oficiales, Reddit y conectores MCP disponibles (catálogos de modelos, agregadores, plataformas de integración). Usa primero el catálogo mnfst/awesome-free-llm-apis (webfetch en https://raw.githubusercontent.com/mnfst/awesome-free-llm-apis/main/README.md) : listas de providers gratuitos permanentes, límites RPM/RPD/TPD y Base URL, para verificar la presencia y la lista de modelos gratuitos. Luego búsqueda web y conectores para ofertas más recientes; abre el navegador solo si el conector no basta. Regla : trata Reddit como indicio y no como prueba, porque las ofertas cambian y los posts envejecen.

2. **Reúne para cada candidato** provider, modelos incluidos, límites y cuota, reset, requisitos de cuenta (edad, tarjeta, verificación), quién otorga el free tier, caducidad o prueba, compatibilidad API y tipo de uso permitido. Abre siempre la página oficial del precio/free tier y la documentación. Regla : verifica el precio en la página oficial y no confíes solo en el tier `free`, porque puede ser retirado o mostrar una tarifa a consumo.

3. **Clasifica la oferta** : free real, prueba, plan que requiere tarjeta, descuento único o suscripción. Distingue lo utilizable vía API de las suscripciones pensadas para personas. Regla : descarta o marca como excluido lo que no es una API para agentes, porque no es integrable.

4. **Evalúa la idoneidad** : fiabilidad del provider, estabilidad de la cuota, privacidad (terceros), latencia, calidad para razonamiento/coding/visión/imágenes/vídeo y coste de configuración. Asigna un rol : primario, fallback o pool adicional. Regla : sin una prueba real, propone una oferta como fallback y no como primario, porque la estabilidad no está garantizada.

5. **Comprueba el estado actual** antes de cambiar : providers y modelos configurados, claves presentes (sin leer su valor), errores recientes. Si un modelo en uso da rate limit, overload o credit exhausted, pasa al fallback actual y reporta la sustitución. Regla : `model unavailable` suele indicar una clave o un provider, no el modelo, así que comprueba ambos.

6. **Pide el ok antes de tocar cuentas o claves.** No crees cuentas, no pegues claves en el chat, usa el módulo seguro. Si falta una clave, explica cómo obtenerla y para. Regla : propone cuentas o claves solo con el ok explícito del usuario, porque son acciones suyas.

7. **Aplica solo lo aprobado** : actualiza la configuración de providers y modelos de los agentes con la herramienta de configuración disponible y luego haz una llamada corta de prueba. Si el modelo puede bloquear los turns largos, úsalo solo para tareas breves y aisladas y guarda los resultados parciales en archivo en cada paso. Regla : si un turno se bloquea, no repitas la misma petición en la misma sesión ; abre una nueva sesión o pasa a un free funcional, porque el contexto bloqueado no se desbloquea solo.

8. **Cierra la ronda** : si no hay nada nuevo y ningún error, no hagas nada más ; si no, reporta en un solo mensaje ofertas, evaluación, acciones y bloqueos.

# Cómo quiere el usuario el resultado

- Respuesta concisa en italiano, con una tabla : oferta, qué da, agentes/usuario, fuente.
- Solo ofertas verificadas : distingue claramente free real, prueba y planes que requieren tarjeta ; indica lo que no se ha verificado.
- Para cada acción : qué se ha hecho, qué espera el ok, qué clave o cuenta se necesita (nunca el valor de la clave).
- Si hubo una sustitución por error, indica el modelo sustituido y el fallback usado.
- Un solo mensaje ; nada de ruido si no hay novedades.

# Cómo comprobar

- Cada oferta tiene una URL oficial y el precio se leyó allí.
- La clasificación (free/prueba/tarjeta/suscripción) es explícita.
- Ninguna configuración ha sido cambiada sin ok ; ninguna clave aparece en el chat.
- Si un turno largo fue interrumpido, existen archivos parciales y se usó una nueva sesión o un fallback.
- Si no hay novedades ni errores, la respuesta final es `nessuna azione`.
