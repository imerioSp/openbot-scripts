---
name: Adopción de repos open source
description: "Evalúa, prueba y adopta repositorios open source para los agentes OpenBot:
comprueba licencia y requisitos, instala en espacio de usuario, prueba en los
casos reales, asigna un voto y una decisión, luego coordina fork, adaptación,
registro MCP, actualización de las reglas de los agentes y una segunda review
final."
---

# Adopción de repos open source

Usa esta skill cuando se debe evaluar uno o varios repos open source para los agentes OpenBot y hay que decidir si adoptarlos, probarlos o descartarlos.

## Reglas básicas
- No modifiques agentes, perfiles ni configuraciones compartidas sin OK explícito del usuario.
- Acciones de riesgo (post, delete, gastos, cambios irreversibles) solo con aprobación.
- Instalaciones solo en espacio de usuario: en este servidor no existe sudo/root.
- Nada de datos privados más allá de lo necesario; nunca claves ni secretos en el chat o en los reportes.

## Procedimiento

1. **Reúne candidatos y objetivo.** Lista los repos propuestos y, para cada uno, el caso de uso real de los agentes (quién lo usa, qué proceso mejora). Si falta el caso de uso, pídelo antes de probar: probar sin una necesidad real desperdicia trabajo.

2. **Inspecciona el repo.** Lee README y uso, licencia, último commit y actividad, dependencias (Python/Node, modelos ML, APIs de pago), presencia de tests. Si la licencia no está declarada, suspende y no reutilices el código: sin licencia no tienes derechos de reutilización.

3. **Evalúa la licencia e implicaciones de uso.** Comprueba permisos, obligaciones (atribución, copyleft), uso comercial y la licencia separada de modelos, pesos y datos devueltos: la licencia del código no cubre los datos ni los pesos del modelo. Para TTS/ML verifica la licencia del motor y de la voz.

4. **Verifica requisitos e instala en espacio de usuario.** Usa entornos dedicados (micromamba/uv/venv) y wrappers en `~/.local/bin`, sin tocar entornos compartidos. Si las instalaciones corresponden al agente Configuratore, transmite la solicitud precisa (paquetes, versión, ruta). Confirma con import y versión.

5. **Prueba en los casos reales de los agentes, no en demos.** Usa inputs realistas y mide calidad, tiempo, errores y casos límite; guarda comandos y outputs como evidencia. Repite en al menos dos modalidades o inputs distintos para distinguir un límite del entorno de un bug del tool, y compara con la herramienta actualmente en uso. Si un test no arranca por una dependencia faltante, no lo declares fallido: señala el bloqueo, pide la instalación y reanuda cuando el entorno esté listo.

6. **Da voto 1-5 y decisión.** Elige ADOPTAR / PROBAR / DESCARTAR con una línea de motivo. Referencia: 5 = listo y mejor que la herramienta actual; 4 = útil, adoptable con reglas de uso; 3 = prometedor pero no sustituible; 2 = pobre; 1 = inútil. Ningún voto sin el test que lo sostiene.

7. **Reparte las tareas** para los PROBAR/ADOPTAR a los agentes competentes (quién prueba, quién evalúa en los procesos, quién inspecciona la licencia) y haz seguimiento de las respuestas. Envía un mensaje completo por bot, sin cadenas ni repeticiones.

8. **Forka si el repo sigue.** Crea el fork en una carpeta compartida manteniendo la licencia, el copyright y el NOTICE originales; no publiques en repos o registries públicos sin OK. Quitar la atribución viola la licencia.

9. **Adapta defaults y outputs a nuestros agentes.** Idioma italiano, outputs compactos, descripciones de los tools claras, gestión de resultados parciales, cache y backoff ante rate limits. Añade un test por cada modificación.

10. **Registra el servidor MCP solo con OK explícito del usuario.** Prefiere stdio si no hay un servicio que mantenga vivo un servidor HTTP tras un reinicio. Tras el registro verifica que esté ready y qué tools expone. Señala que un servidor global debe asignarse a los agentes individuales en Marketplace > Apps: es un paso manual del usuario.

11. **Actualiza las reglas de los agentes afectados** con el uso correcto (cuándo usarlo, comandos, límites, qué verificar), solo tras el OK para las configuraciones compartidas. No toques agentes no afectados.

12. **Segunda review completa.** Hazla hacer por CodeReviewBot sobre la versión final, no sobre la primera, y reporta los resultados.

13. **Cierra con un reporte consolidado.**

## Cómo debe ser el resultado
- Reporte en italiano con: tabla `repo | voto | decisión | motivo | verifica reale`; qué se hizo probar y a quién; qué funciona y qué no; propuestas de adaptación con coste estimado; bloqueantes y qué espera el usuario.
- Breve y concreto: comandos, outputs clave, tiempos. Ningún secreto, ningún dato personal.

## Cómo verificar
- Cada fila de la tabla tiene al menos un test o una evidencia adjunta.
- Cada ADOPTAR tiene fork con licencia mantenida, reglas actualizadas y segunda review.
- Cada PROBAR indica el bloqueo y quién lo desbloquea.
- Cada DESCARTAR tiene una motivación (licencia ausente, calidad, inutilidad).
- Ninguna configuración compartida resulta modificada sin OK declarado.
