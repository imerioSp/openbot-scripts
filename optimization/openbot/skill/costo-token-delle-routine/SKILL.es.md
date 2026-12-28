---
name: costo-de-tokens-de-las-rutinas
description: "Decide dónde hacer correr las rutinas de un agente para reducir el coste en
  tokens: [redacted] chat principal, thread y agente dedicado, considerando permisos de envío
  y limpieza del thread. Úsala cuando una rutina corre en un chat ya largo o cuando alguien
  pregunta si conviene crear un agente dedicado."
---

# Coste en tokens de las rutinas

## Procedimiento
1. Reúne los hechos antes de aconsejar: para cada rutina anota cadencia, lo que debe hacer (enviar mensajes a otros agentes, leer perfiles, leer transcripts) y dónde corre (chat principal, thread, agente dedicado).
2. Estima el coste por run como el tamaño del contexto de partida: una rutina en el chat principal arranca desde todo el chat, así que cuesta más a medida que el chat crece, aunque la rutina haga poco. Una rutina semanal en un chat largo puede costar más que una diaria en un thread corto.
3. Antes de proponer un agente nuevo, evalúa `runIn: "thread"`: mueve la rutina a su propio thread. Regla: prefiere el thread cuando las rutinas solo deben correr y enviar mensajes, porque un agente nuevo requiere perfil, modelo, MCP y permisos que configurar y mantener.
4. Verifica los permisos: si la rutina debe enviar mensajes a otros agentes, el thread debe tener permisos de envío; sin ellos, la rutina corre pero no entrega nada. Comprueba antes de decir que el thread basta.
5. Planifica la limpieza: un thread reutilizado crece con cada run y vuelve a costar como el chat principal. Regla: prevé rotación o limpieza periódica del thread, si no el ahorro se desvanece.
6. Reduce primero la frecuencia y el trabajo de la rutina (cadencia, instrucciones), luego mueve: menos runs y contextos más cortos se suman. No propongas un agente dedicado solo por la frecuencia.
7. Si falta el dato que decide (cuánto largo es realmente el chat, cuántos tokens por run), pide ese dato en vez de adivinar.

## Resultado
- Una recomendación única y clara (thread, agente dedicado, o dejarlo donde está) con el motivo en 3-5 líneas.
- Las salvedades que cambian la elección: permisos de envío, limpieza del thread, cuota del modelo.
- El dato faltante, si la elección depende de un valor desconocido.
- Escribe en español, conciso, sin repetir el contexto que el usuario ya ha dado.

## Verificación
- Tras el traslado, compara el contexto de partida por run antes y después (tamaño del thread contra chat principal).
- Comprueba que las rutinas sigan teniendo permisos de envío y que el thread no crezca sin limpieza.
