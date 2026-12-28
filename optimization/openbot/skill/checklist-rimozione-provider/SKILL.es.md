---
name: checklist-rimozione-provider
description: "Elimina un provider AI de todos los puntos, no solo de los archivos de
  configuración, y verifica antes de declararlo eliminado. Úsala cuando un provider
  deba desactivarse o retirarse de OpenBot/OpenCode."
---

# Checklist eliminación de provider

## Resultado esperado
El provider ha desaparecido de cada punto, no solo de los archivos, y la declaración "eliminado" está verificada.

## Procedimiento
1. Busca el provider en todas partes: `opencode.json`, provider-runtimes, catálogo OpenBot, claves API guardadas, servidores MCP, variables de entorno y modelos principales/fallback de cada agente.
2. Revisa también los ajustes de la app, no solo los archivos: provider, modelos y claves pueden quedar en la UI.
3. Antes de tocar, anota cada ruta encontrada y guarda aparte una copia de las entradas.
4. Elimina en orden: agentes (principal y fallback), catálogo/runtime, claves, archivos residuales.
5. Verifica después: ningún agente lo usa, el catálogo no lo lista, ninguna clave queda.
6. Solo entonces declara "eliminado", enumerando los puntos verificados y los que no has podido controlar.

## Restricciones
- No borres datos que no sabes reconstruir: muévelos a un backup.
- Si un punto no es verificable, dilo en vez de declarar la operación completa.
- Nunca compartas claves o secretos en el chat.

## Verificación
Una búsqueda final del nombre o del id del provider no devuelve nada en las rutas controladas.