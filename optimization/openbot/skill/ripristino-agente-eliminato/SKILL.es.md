---
name: ripristino-agente-eliminato
description: Recrea un agente eliminado por error con el mismo perfil, modelo y accesos, recupera rutinas y skills y declara lo que no es recuperable. Úsala cuando un agente ha sido borrado y hay que restaurarlo sin reactivar rutinas incompatibles.
---

# Restauración de agente eliminado

## Procedimiento

1. **Identifica el agente eliminado.** Usa el id facilitado por el usuario; si falta, busca en el log de eventos por nombre y propietario. Si los resultados son ambiguos, haz una sola pregunta de aclaración. Regla: no declares recuperables chat, archivos o memoria, porque el borrado es definitivo.
2. **Recrea el agente.** Copia perfil, descripción, modelo/provider y accesos/conectores del agente viejo. Verifica la configuración del nuevo agente antes de continuar. Regla: no cambies modelo ni permisos, si no no es una restauración equivalente.
3. **Recupera las rutinas del log de eventos de la base de datos.** Filtra los eventos sobre el viejo id y reconstruye las rutinas. Regla: no inventes rutinas ausentes; si el log no las contiene, decláralo.
4. **Reasigna las skills.** La librería compartida queda intacta: reasigna las conocidas; si la lista exacta no es recuperable, asigna las más adecuadas al rol y dilo. Regla: no presentes la selección como la lista original.
5. **Recrea las rutinas en pausa y comprueba la compatibilidad.** Antes de activarlas verifica sistema operativo, shell y rutas respecto al host. Regla: no actives una rutina escrita para otro sistema (p. ej. PowerShell y rutas Windows en servidor Linux), porque fallaría o podría mover/borrar datos equivocados; propone adaptarla o déjala en pausa.
6. **Ejecuta un control ligero.** Asigna al nuevo agente una tarea breve en sola lectura para confirmar entorno y modelo. Regla: ninguna modificación durante el primer control.
7. **Reporta al usuario en un solo mensaje.** Enumera rutinas recreadas, skills reasignadas, lo que se ha perdido y las decisiones abiertas (adaptar o dejar en pausa). Regla: nada de claves ni valores secretos en el resumen.

## Cómo debe ser el resultado

Conciso, en italiano, orientado a las acciones: qué se ha restaurado, qué no es recuperable, qué debe decidir el usuario. No prometas una restauración completa si no lo es.

## Verificación

- El agente existe con perfil, modelo y accesos equivalentes.
- Las rutinas recuperadas están presentes, en pausa y ya comprobadas para SO/shell.
- Las skills compartidas están asignadas.
- El usuario ha recibido un único resumen con pérdidas declaradas y próximas decisiones.
