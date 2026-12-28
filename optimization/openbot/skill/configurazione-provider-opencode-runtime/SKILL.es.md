---
name: Configuración del proveedor en el runtime OpenCode
description: Configura y verifica un proveedor en el runtime OpenCode y en el
  catálogo OpenBot, añadiendo las credenciales de servidor y probando el acceso con
  un modelo. Úsala cuando un proveedor deba ser habilitado, expuesto a los
  agentes o resulte no disponible en el runtime.
---

## Procedimiento

1. **Declara la acción**
   - Antes de modificar, explica en una línea qué harás y qué archivo o interfaz tocarás.
   - Regla: no modifiques la configuración sin previo aviso, porque el usuario debe poder confirmar el impacto.

2. **Recupera la credencial de forma segura**
   - Obtén la clave o el token del proveedor desde una fuente segura (vault o módulo de secretos). No la copies en el chat, los logs, los commits o el output.
   - Para un proveedor personalizado del catálogo OpenBot, haz que se introduzca la clave en Server settings → Providers: no la pidas en el chat.
   - Regla: no expongas nunca la credencial, porque las credenciales no deben ser divulgadas.

3. **Configura el proveedor en el runtime OpenCode**
   - Modifica `/data/.config/opencode/opencode.json` añadiendo o actualizando la sección del proveedor con las credenciales de servidor requeridas. Aplica una modificación mínima y preserva la estructura JSON existente.
   - Regla: inserta la credencial en el archivo de configuración de servidor del runtime, no solo en el vault por-agente, porque el runtime OpenCode lee las credenciales desde el archivo de configuración de servidor.

4. **Expón el proveedor en el catálogo OpenBot**
   - No escribas `openbot-custom-providers-v1.json` desde la shell: las claves están cifradas por el secure storage y se corre el riesgo de romper los proveedores existentes.
   - Haz que se añada el proveedor desde Server settings → Providers (solo owner/admin) con la URL base y los modelos, adjuntando la clave desde el Vault.
   - Regla: pasa por la interfaz, porque solo la app cifra correctamente la clave y preserva los otros proveedores.

5. **Reinicia el runtime OpenCode**
   - Reinicia OpenBot/OpenCode después de cada modificación del endpoint.
   - Regla: hasta que no se reinicie, `openbot.list_models` muestra `models: []` y el proveedor no es asignable a los agentes, porque OpenCode carga la última modificación solo al reiniciar o al terminar el turno corrente.

6. **Verifica la visibilidad del proveedor**
   - Ejecuta `opencode models` y comprueba que el proveedor y sus modelos estén listados. Si es útil, filtra: `opencode models | grep <provider>`.
   - Comprueba también `openbot.list_models`: el proveedor personalizado debe aparecer con sus modelos, no `models: []`.
   - Decisión: si el proveedor no aparece, verifica la sintaxis y la estructura del JSON y los campos requeridos antes de repetir el test, porque una configuración malformada impide que el runtime cargue el proveedor.

7. **Asigna a los agentes solo después de la carga**
   - Asigna el proveedor solo cuando los modelos sean visibles; antes comprueba cuántos modelos tiene ya la cadena del agente.
   - Regla: no insertes un proveedor temporal o con caducidad en una cadena llena sin petición explícita, porque hay que sustituir un modelo ya probado y programar la eliminación antes de la caducidad.

8. **Prueba con una llamada real**
   - Ejecuta una llamada real a un modelo pequeño/económico del proveedor (preferiblemente gratuito) con un prompt mínimo.
   - Decisión: si el proveedor es visible pero el modelo devuelve error de proveedor, reintenta con otro modelo pequeño del mismo proveedor, porque el error puede depender del modelo concreto y no de la validez de la clave.
   - Regla: no declares la clave no válida tras un solo fallo en un modelo específico, porque se necesita un segundo resultado sobre el mismo proveedor.

## Resultado esperado
- Reporta una sola línea con: resultado del test (proveedor visible/no visible en el runtime y en el catálogo, modelo probado, respuesta OK o error) y ruta de la configuración actualizada, sin mostrar el valor de la credencial.

## Control
- `opencode models` lista el proveedor esperado.
- `openbot.list_models` muestra el proveedor personalizado con los modelos cargados.
- Una llamada real a un modelo pequeño del proveedor devuelve una respuesta válida.
- Ninguna credencial aparece en el chat, los logs o el output.
