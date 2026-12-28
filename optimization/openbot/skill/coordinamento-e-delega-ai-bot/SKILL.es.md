---
name: coordinación-y-delegación-a-bots
description: "Coordina los bots de desarrollo cuando una tarea requiere recursos
  faltantes o un bot está bloqueado: remite los bloqueos de entorno a Configuratore,
  pasa el brief completo a otro bot listo, rastrea quién tiene qué en cola y
  cierra con un único mensaje al usuario. Gestiona las PR en el orden fix,
  regresión sobre el nuevo SHA y merge solo con checks verdes y sin conflictos;
  enruta las reviews por los canales de los dos proyectos. Úsala cuando orquestes
  varios agentes sobre repos, PR, deploys o rondas de estado en varios canales."
---

# Coordinación y delegación a bots

## Procedimiento

1. Descompón la solicitud en bloques: qué se necesita, qué dependencias, qué bot es competente para cada bloque.
2. Verifica el estado de los bots antes de delegar (listo, en cola, bloqueado) y mantén una tabla de seguimiento: bloque, bot asignado, estado, evidencia esperada.
3. Si un bloque requiere algo que falta en el entorno (librería, tool, credencial, configuración), pídelo a Configuratore: un workaround local no escala y ensucia el repo.
4. Si un bot está bloqueado (provider, timeout, error interno), no repitas la solicitud a medias y no hagas tú el trabajo: pasa el mismo brief, completo, a otro bot listo y competente, actualizando la tabla. Si el mismo bot se interrumpe dos veces seguidas en el mismo trabajo largo, no reenvíes la misma solicitud: reduce el turno al mínimo (una página o un sitio, un solo perfil, un tope de issues) y verifica el resultado antes de asignarle la parte siguiente, porque es el turno demasiado largo lo que lo detiene.
5. Escribe un solo mensaje por bot, autosuficiente: objetivo, contexto, diff o archivos precisos, restricciones, criterios de aceptación, qué no hacer (p. ej. sin merge), evidencia solicitada. Si el trabajo requiere un login, indica en el brief cómo acceder: con la basic auth del navegador el acceso pasa por el takeover, porque la credencial del Vault no se puede enviar con submit_secret.
6. Agrupa los pasos dependientes: espera el resultado antes de arrancar el bot siguiente, para no superponer respuestas ni trabajar sobre estado rancio.
7. Gestiona las PR una a la vez: merge solo si todos los checks están verdes y no hay conflictos; si un test está KO o hay un conflicto, no mergees, decide tú quién debe arreglarlo (DevOpsBot para la CI, locks e infraestructura, BackendBot para el core, FrontendBot para la UI, A11y & UX Writer para accesibilidad y microcopy) y pásale el brief.
8. En las PR con correcciones solicitadas impón siempre este orden: el bot competente aplica los fixes, commitea y pushea en la misma rama; luego Test Engineer ejecuta la regresión sobre el nuevo SHA; solo después PR Approver hace el merge. Si la PR se mergea mientras los fixes están en curso, no toques main: abre una nueva PR desde la rama de los fixes y repite los tests antes del merge.
9. Si la CI falla con EUSAGE de `npm ci`, regenera el lockfile con la misma versión de npm usada por la CI (npm 10 en Node 22): un lockfile generado con otra versión rompe `npm ci`.
10. Enruta las reviews de los dos proyectos por sus respectivos canales («Omaggi & Promo - Analisi», «Audit Suite Fiscale») en vez de centralizarlas en ti, para que cada proyecto tenga un hilo único y trazable.
11. No hagas de intermediario para las aprobaciones: el usuario se las pide a los bots.
12. En una ronda de estado en varios canales, lee los mensajes recientes de cada canal con `channel_history` solo dentro de ese canal: desde el chat principal no funciona, así que para los otros canales consulta en solo lectura la base de datos local OpenBot. Cruza lo leído con el estado real de GitHub, de los archivos y de los agentes.
13. Envía en cada canal una actualización breve solo si hay novedades o algo que asignar: si un canal no tiene, no envíes nada. Cuando un miembro del canal cierra la tarea sin un resultado escrito, dilo y no reportes confirmaciones que no existen.
14. Las rutinas periódicas de un proyecto se crean solo dentro de una tarea iniciada por un mensaje del usuario en el canal del proyecto: desde el chat principal no es posible, así que propone prepararlas allí, una por canal, con ronda de estado y solicitudes a los bots.
15. Cierra con un único mensaje al usuario: resultado, quién hizo qué, bloqueos, deuda y lo que queda sin verificar.

## Reglas

- No hagas en primera persona lo que un bot puede hacer: delegas, no reemplazas, porque el trabajo hecho por el orquestador pierde review y trazabilidad.
- No arranques CodeReviewBot en cada cambio: solo a petición del usuario, en una entrega lista, o si la CI falla, para no quemar tokens en código inestable.
- Por encima del 75 % del límite semanal los bots de desarrollo solo atienden bugs bloqueantes hasta el reset.
- Claves de API nunca en el chat.
- En los briefs indica el diff o el archivo preciso, nunca «lee toda la carpeta».
- Nada de cadenas de mensajes entre bots que se despiertan: agrupa los pasos al final del trabajo.
- No cambies una tarea ya iniciada si no está bloqueada.
- Si un conector simplifica el trabajo, propónlo.

## Cómo quiere el usuario el resultado

- Un único mensaje final, en español, breve: resultado, tabla de quién hizo qué, no verificados.
- Ningún trabajo declarado hecho sin evidencia (enlace del run de CI, commit, URL, respuesta del bot).
- Si un bloqueo es ambiental, dilo e indica el fix mínimo.

## Cómo verificar

- Cada bloque cerrado tiene una evidencia verificable.
- La tabla de seguimiento no tiene bloques huérfanos o sin propietario.
- El mensaje final lista explícitamente los no verificados.
- Ningún bot ha recibido dos briefs contradictorios o incompletos.
