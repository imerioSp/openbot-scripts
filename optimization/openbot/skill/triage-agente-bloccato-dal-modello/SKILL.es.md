---
name: Triage agente bloqueado por el modelo
description: Diagnostica un agente que no avanza (turno parado, pasos repetidos,
  "model unavailable", pool free agotado) y decide si reintentar, cambiar de modelo o
  provider, o trocear el trabajo. Úsala cuando un turno se bloquee o se repita, o cuando
  la cuota free de un provider se haya agotado.
---

# Triage agente bloqueado por el modelo

Objetivo: entender en pocos minutos por qué un agente no avanza y desbloquearlo sin perder
trabajo.

## Señales y causa probable

| Señal | Causa probable | Primera acción |
|---|---|---|
| "The agent stopped", turno sin texto | modelo lento o inestable | abre `list_agents`, lee el modelo, prueba una tarea mínima |
| "Model unavailable" | provider, clave o conector | revisa provider y clave; no es el modelo |
| Límite de modelos free alcanzado | quota del pool agotada | espera el reset o pasa a un free de otro provider |
| Pasos repetidos, mismo tool en bucle | contexto demasiado grande o instrucción ambigua | trocea el trabajo, contexto nuevo más pequeño |
| Turnos interrumpidos siempre en el mismo modelo | modelo inadecuado para trabajos largos | usa ese modelo solo para tareas breves y aisladas |
| Respuesta 200 pero contenido vacío | el modelo de razonamiento consumió los tokens en el pensamiento | repite con budget output mayor; si persiste, cambia de modelo |
| "Internal service failure" en `opencode-go/*` | inestabilidad temporal del catálogo Go (misma clave que `opencode`) | prueba el equivalente `opencode/...` u otro provider free; no cambies de clave |
| Turno fallido con "could not save this turn" o "database is locked" | concurrencia de escritura en la base SQLite, no el modelo | sigue la skill "Mitigare lock SQLite OpenCode"; no reenvíes la misma petición |

## Procedimiento

1. Lee el estado real con `openbot.read_agent` o `list_agents`: provider, modelo, fallback, límites.
2. Haz un test mínimo con la clave configurada (si tienes la skill "Test live provider y modelo", síguela). Un "model unavailable" con clave válida indica provider o conector, no el modelo.
3. Si es quota free: no reenvíes la misma petición en la misma sesión. Espera el reset (las rutinas con `limitPolicy: wait` arrancan solas) o pasa a un free de otro provider.
4. Si el turno se paró a mitad del trabajo: guarda los resultados parciales en un fichero, luego empieza con un contexto nuevo y más pequeño, no con la misma sesión.
5. Si el modelo se bloquea solo en trabajos largos: deja ese modelo como último fallback y trocea la tarea en pasos verificables.
6. Verifica la reanudación con un paso pequeño y concreto, no con « debería funcionar ».

## Reglas

- No reinstales ni reconfigures un provider sin motivo: primero distingue clave, provider y modelo.
- No cambies el modelo de un agente sin decirlo: reporta qué modelo aconsejas y por qué.
- Un turno bloqueado no es un error del usuario: desbloquea tú, pide solo por claves o decisiones de coste.

## Verificación

- Una petición mínima recibe una respuesta con el modelo esperado.
- El trabajo reanudado produce un resultado verificable (fichero, test, páginas), no solo un mensaje de estado.
- Informe final: causa, acción hecha, resultado, paso siguiente.
