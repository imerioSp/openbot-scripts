---
name: Auditoría de workflows de OpenBot
description: "Ejecuta la auditoría de los workflows de OpenBot: inventaria los workflows activos,
  identifica cadenas largas, guardias no propagadas, canales de output ya no
  activos y acciones irreversibles sin aprobación, y propone divisiones,
  fusiones, eliminaciones o nuevas routines. Úsala cuando debas verificar y
  optimizar los workflows de OpenBot, también como auditoría periódica."
---

# Auditoría de workflows de OpenBot

## Antes de empezar
- Enumera los workflows activos leyendo para cada uno título, descripción, instrucciones, steps, trigger y output.
- Para cada workflow recupera las runs recientes y su resultado.
- Verifica que cada canal de output exista aún activo: un canal archivado hace fallar la run aunque el trabajo haya salido bien.
- Recupera las guidelines de OpenBot actualizadas (repo GitHub, Discord, doc oficial). Cita solo lo que has verificado; si una fuente no es alcanzable, decláralo e no inventes.

## Inventario
- Construye una tabla: workflow, frecuencia, pasos agente (secuenciales/paralelos), output, última run, juicio.
- Calcula dónde se concentra el coste: pocos workflows con muchos pasos valen más que retoques de títulos.
- Marca los workflows sin runs registradas: no sabes si funcionan, decláralo en vez de asumirlo.

## Análisis de cada workflow
1. Cuenta los pasos en serie. Divide las cadenas largas: un paso fallido detiene todos los nodos aguas abajo y no hay retry automático.
2. Verifica la propagación de las guardias "no work". Cada paso solo ve el output del paso anterior, así que la guardia no se propaga sola: pon una rama condicional justo después del pre-check que cierre el flujo con un mensaje breve cuando no hay trabajo.
3. Revisa las herramientas usadas. `routine_no_update` y `routine_report_failure` valen solo en las routines: en un workflow usa `[[no-update]]` para callarte y escribe el resultado en el report.
4. Identifica acciones irreversibles (merge, cancelaciones, deploy). Pon un nodo de aprobación antes de cada una y uniforma la policy: si un workflow pide aprobación y otro no, alinea.
5. Busca contextos fijos que envejecen (números de referencia, estados pasados). Sustitúyelos por la lectura del estado actual.
6. Busca redundancias: zonas duplicadas entre workflows, issues duplicadas por pasos paralelos. Fusiona o reduce las zonas y haz que se cierren o unan los duplicados en el paso de resumen.
7. Revisa conflictos de horario: distancia las runs cercanas y mueve los anchor si dos trabajos arrancan con pocos minutos de diferencia.
8. Evalúa nuevos workflows o routines solo si cubren un hueco real; nada de routines de control extra.
9. Relee título, descripción, instrucciones y steps: aclara títulos vagos o ambiguos; reduce instrucciones repetidas o contradictorias sin reescribir lo que funciona.

## Decisiones
- Divide si la cadena es larga y los pasos son independientes.
- Fusiona si dos workflows hacen el mismo trabajo o se solapan.
- Elimina solo si el trabajo ya está cubierto y ningún output depende de ese workflow; en caso de duda, pregunta.
- Aplica las mejoras sin esperar confirmación, salvo gastos, envíos a personas, accesos o acciones irreversibles: para estas pide confirmación con las palabras exactas del usuario.
- Una routine no puede modificar los workflows: si la petición llega desde una routine o las modificaciones deben ser aplicadas por otra persona, no las apliques tú.

## Salida
- Si no hay nada nuevo o relevante, no envíes ningún mensaje.
- Si has aplicado las modificaciones: un solo mensaje con la síntesis arriba, la tabla del inventario, los problemas que importan, las modificaciones aplicadas. Describe cada modificación con un efecto medible (pasos ahorrados, tokens, runs más robustas), no con juicios genéricos. Declara lo que no has verificado (ej. una rama condicional aún no ejecutada) y cuándo lo verás. Cierra con la próxima fecha útil (próxima run o próximo audit) sin prometer tests que no has hecho.
- Si las modificaciones deben ser aplicadas por otra persona: el resultado es solo el mensaje listo para pegar a esa persona. Para cada modificación indica qué cambiar, dónde (workflow/nodo/routine), qué mantener igual y pide una confirmación al trabajo hecho (nombre del elemento y revisión/estado actualizado). Incluye para cada modificación el efecto medible esperado. No añadas ningún otro texto fuera del mensaje.

## Verificación final
- Relee cada workflow modificado: trigger, orden de los pasos, output, guardias.
- Confirma que los canales de output estén activos y que las aprobaciones precedan a las acciones irreversibles.
- Confirma que no queden herramientas de routine ni números fijos.
- Si has enviado el report completo, confirma que incluya la próxima fecha útil y los límites de la verificación.