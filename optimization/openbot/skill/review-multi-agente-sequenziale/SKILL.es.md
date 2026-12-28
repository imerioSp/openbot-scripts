---
name: review-multi-agente-sequenziale
description: "Ejecuta una revisión multi-agente secuencial: interroga a un agente a la vez eligiéndolo según la necesidad real, pide a cada uno una contribución esencial para su rol y cierra con un único informe que separa bloqueantes de go-live, deuda declarada y nice-to-have."
---

# Revisión multi-agente secuencial

Usa esta skill cuando el usuario pide una verificación o revisión total con varios agentes sobre un proyecto o repo, o cuando debes coordinar varios bots de desarrollo sin contratarlos a la vez.

## Procedimiento

1. **Fija el estado de partida** antes de contactar a nadie. Comprueba rama y último commit (`git log -1 --oneline`, `git status`), PRs/issues abiertas (`gh pr list`, `gh issue list`) y la producción (`Invoke-WebRequest` en las páginas clave, status HTTP y headers). Anota los valores: sirven para distinguir novedades de reconfirmaciones.
   - No partas de una suposición: si otro agente ya ha reportado un resultado, verifícalo o decláralo para reconfirmar, no lo copies en el informe.

2. **Elige los roles que sirven de verdad** y ordénalos por dependencia: primero quien verifica el estado operativo y la infraestructura (CI, deploy, secretos, entornos), luego quien evalúa arquitectura y contratos, luego quien busca gaps de QA y cobertura de tests, por último quien cuida la calidad y limpieza del código. Si un rol no tiene nada que añadir, sáltalo.

3. **Interroga a un agente a la vez.** Un solo mensaje por agente, completo y autosuficiente: contexto, pregunta dirigida y formato esperado (`Status`, `Result`, `Evidence`). Pon `priority: false` salvo espera bloqueante.
   - Pide la contribución esencial de su rol, no una opinión genérica: qué está en verde, qué falta para el go-live, con evidencia. Evita peticiones vagas de revisión.
   - Indica archivos o diffs precisos; nunca pidas leer toda la carpeta.
   - No arranches el agente de code review en cada cambio: solo ante petición explícita, en una entrega lista o si la CI está roja.

4. **Espera la respuesta antes de pasar al siguiente.** No envíes un segundo brief mientras el primero está en vuelo: las respuestas se solapan y no sabes a quién atribuir un gap. Elige al siguiente según lo que ha emergido (un problema de CSP abre un rol seguridad, un gap de test abre un rol QA).

5. **Gestiona las respuestas sin ruido.** Si un agente reconforma un resultado ya conocido, registra ninguna novedad y no abras un nuevo giro. Si está bloqueado, reporta el bloqueo una vez con la causa y sigue: repetir la misma petición no cambia el resultado.

6. **Cierra con un único informe** al usuario, no con varios mensajes ni con un nuevo giro entre bots. Tres secciones fijas:
   - **Bloqueantes go-live**: qué impide la producción, con impacto y fix esperado.
   - **Deuda declarada**: qué puede salir así siempre que esté documentado en changelog o ADR.
   - **Nice-to-have**: mejoras que no bloquean.
   Para cada punto: agente que lo detectó, evidencia (archivo, comando, output), esfuerzo estimado si se conoce. Cierra con lo que falta al usuario: acciones que solo él puede hacer (dominio, secretos, aprobaciones).

## Cómo quiere el usuario el resultado

- Un solo mensaje final, sintético, en italiano, con las tres secciones en el orden de arriba.
- Cada afirmación tiene una evidencia verificable; nada de estado deducido o copiado de otro agente.
- No muestres claves API ni secretos, siquiera parciales.
- No propongas un nuevo giro de agentes salvo que sea imprescindible.

## Verificación antes de entregar

- Estado de producción comprobado en vivo (status HTTP, no solo el reporte de otro).
- Cada rol previsto ha respondido o ha sido saltado con motivo.
- Ningún punto duplicado entre las secciones; cada bloqueante es realmente tal.
- El informe contiene las acciones pedidas al usuario para el go-live.
