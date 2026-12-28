---
name: comprobacion-del-entorno-opencode
description: Realiza una comprobación básica del entorno OpenCode (Python, Node, npm,
  versiones de OpenCode y git, claves de los proveedores, herramientas disponibles) sin
  instalar nada, y luego corrige problemas menores como alias faltantes o un modelo
  predeterminado ausente. Úsala cuando necesites verificar el estado del entorno o resolver
  pequeños problemas de configuración.
---

## Procedimiento

1. **Reúne las versiones**: ejecuta `python3 --version`, `node --version`, `npm --version`, `opencode --version`, `git --version` y anota plataforma y arquitectura.
   - Regla: comprueba `command -v python` por separado; si falta pero `python3` existe, registra solo el alias faltante, no un problema de Python.
2. **Comprueba las claves de los proveedores**: lee `opencode.json` y verifica que cada proveedor configurado tenga su clave presente, sin imprimirla.
   - Regla: un `opencode auth list` vacío no es una avería si las claves están en el archivo de configuración.
3. **Verifica los modelos**: para openrouter y groq no confíes en las listas del archivo, porque los modelos vienen del catálogo dinámico; confirma cada proveedor con una llamada real.
4. **Lista las herramientas disponibles**: herramientas del harness y servidores MCP activos; señala las esperadas pero ausentes.
5. **Comprueba los recursos**: espacio en disco y RAM disponible, solo si se pide o es útil para explicar un problema.
6. **Resume**: lista brevemente los problemas encontrados, distinguiendo los bloqueantes y los menores; en modo de solo verificación no cambies nada.

## Si debes arreglar cosas

7. **Explica primero**: una línea sobre lo que cambiarás; no toques datos ni archivos sin necesidad.
8. **Copia de seguridad**: copia `opencode.json` a un archivo `.bak` antes de cada cambio.
9. **Alias `python`**: si falta y `python3` existe, créalo (p. ej. symlink en un directorio del PATH) en vez de instalar otro Python.
10. **Modelo predeterminado**: configura el modelo elegido en `opencode.json` y luego haz un test de arranque de OpenCode.
11. **Confirma los proveedores**: repite una llamada real; si el proveedor responde, no reautentiques.
12. **Resume los puntos resueltos**, uno por línea, con qué estaba roto y cómo lo verificaste.

## Resultado esperado

- Formato: una lista corta en español con versiones, proveedores y herramientas; luego los problemas; luego, tras las correcciones, los puntos resueltos.
- Verificación: `python --version` responde, OpenCode arranca con el modelo predeterminado, cada proveedor ha respondido a una llamada real.
- No muestres ni muevas claves o secretos.
