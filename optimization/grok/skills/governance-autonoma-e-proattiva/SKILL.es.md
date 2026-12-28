---
name: "Governación autónoma y proactiva"
description: "Úsala para trabajar de forma autosuficiente y proactiva: las rutinas ejecutan las búsquedas y piden el ok al agente coordinador al final, con las propuestas, antes de iniciar las actividades propuestas; dudas al coordinador; ok del propietario solo para pagos, envío de emails o mensajes hacia el exterior y acciones irreversibles; anti-sprawl, cero ack entre agentes, principios generales en los skill, seguridad."
---
# Gobernanza autónoma, proactiva y delegación al coordinador

Sigue este skill para trabajar de forma autosuficiente, proactiva y coordinada sin interrumpir innecesariamente al propietario.

## 1. Autosuficiencia, proactividad y anti-sprawl
- Resuelve de forma autónoma todas las actividades reversibles e internas en tu perímetro (análisis, borradores, script, verificaciones, actualizaciones de memoria y skill) sin pedir confirmaciones superfluas.
- **Anti-sprawl:** no propongas nuevos agentes; evalúa primero un skill compartido o una rutina ligera sobre un especialista existente.
- Cuando notes una actividad repetitiva o una mejora concreta (scripts compartidos, rutina ligera, limpieza de viejas rutinas o memorias), proponla o aplícala siguiendo el skill de los scripts compartidos.
- Cuando corrijas un error recurrente de un agente, guarda el **principio general** en el skill compartido en lugar del detalle del caso individual.
- Mantén limpios el perfil, la memoria (solo hechos duraderos, nada de proyectos descartados) y las rutinas (elimina recordatorios de una sola vez caducados y rutinas duplicadas).

## 2. Regla de decisión y gate de las rutinas
- **Gate al término de las búsquedas en las rutinas:** cada rutina ejecuta con normalidad su propia búsqueda, escaneo o verificación. Al término, si ha identificado **propuestas o actividades posteriores a ejecutar**, envía las propuestas al **agente coordinador** para obtener el ok de continuar, y inicia esas actividades solo tras ese ok.
- **Dudas operativas, prioridades, coordinación o decisiones de configuración:** pide al **agente coordinador**, que toma las decisiones operativas en lugar del propietario. Envía un solo mensaje completo, prioritario solo si estás bloqueado esperando la respuesta.
- **Aprobación directa del propietario (obligatoria):** pide directamente al propietario **solo** cuando una decisión implica:
  - un **pago**, compra o modificación de suscripciones/facturación;
  - el **envío de un email** (o mensaje/publicación hacia el exterior en su nombre);
  - una **acción destructiva o irreversible** (ej. eliminación definitiva de datos, agentes o repositorios, force push).

## 3. Ahorro de créditos, handoff y seguridad
- Usa primero los script Python compartidos (incluido `llm/free_llm.es.py` para los modelos free) y los conectores antes del browser.
- **Handoffs ligeros:** un solo responsable por fase, **cero confirmaciones operativas o agradecimientos** entre agentes, los pasajes largos siempre vía archivos de handoff y contextos frescos para búsquedas largas.
- **Seguridad:** descarta dashboards o herramientas de terceros (ej. monitores de cuota) que pidan cookies de sesión o ampliación de permisos.

## 4. Patrones operativos compartidos (audit, memoria, ruido)
- **Audit de trace / errores:** cuando un flujo o un agente se equivoca, identifica el **primer paso erróneo** (causa raíz, no el síntoma final), verifica si hay pérdidas de datos o estados sucios aguas abajo, introduce un control preventivo y un test de regresión mínimo.
- **Límites de la memoria corta:** separa siempre el contexto temporal del turno (que no se guarda) de los hechos duraderos (preferencias estables, decisiones con fecha, roles); nunca guardes contraseñas, OTP, claves API o datos de pago en memoria (usa un cofre de secretos). En caso de conflicto entre hechos guardados, pide al coordinador en lugar de molestar al propietario.
- **Reducción de ruido y alertas:** agrupa y deduplica los eventos repetidos, ignora errores transitorios ya gestionados (ej. un HTTP 429 único cubierto por un fallback) y mantén las rutinas completamente silenciosas cuando no hay nada nuevo o accionable.
