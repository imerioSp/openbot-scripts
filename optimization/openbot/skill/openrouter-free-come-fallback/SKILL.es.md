---
name: OpenRouter como fallback
description: Configure los modelos gratuitos de OpenRouter como fallback en OpenCode mediante un proxy local que reescribe /v1 a /api/v1 y un proveedor personalizado en la interfaz, sin modificar el runtime ni gastar nada.
---

# OpenRouter como fallback

## Procedimiento

1. Verifique el acceso directo a la API de OpenRouter usando la clave ya presente en el Vault (`OPENROUTER_API_KEY`), sin mostrarla. Probar cada modelo candidato `:free` con una llamada real y conserve solo aquellos que respondan correctamente.
   - Regla: nunca incluya modelos no probados o los que tengan 429, timeout, error 400 o respuesta vacía.

2. Inicie un proxy local persistente en `127.0.0.1:8788`.
   - Debe reenviar a `https://openrouter.ai`.
   - Debe reescribir el prefijo de la ruta `/v1` a `/api/v1`.
   - Debe preservar el encabezado `Authorization` y los demás encabezados de la solicitud.
   - Regla: no modifique el binario o el runtime de OpenCode; el proxy es la única corrección de la ruta.

3. Verifique el proxy antes de tocar la configuración.
   - Compruebe que el proceso esté activo.
   - Ejecute una llamada de prueba al proxy y confirme HTTP 200.
   - Regla: si el proxy no responde, deténgase y restablezca el estado anterior; no agregue providers que no funcionen.

4. Agregue OpenRouter como proveedor personalizado desde la interfaz OpenCode, sin modificar manualmente `opencode.json`.
   - Ruta UI: Configuración del servidor > Providers > Proveedor personalizado > Agregar.
   - Nombre: `openrouter-proxy`.
   - Tipo: OpenAI-compatible.
   - URL base: `http://127.0.0.1:8788/v1`.
   - API key: seleccione `OPENROUTER_API_KEY` del Vault; no la pegue en texto claro.
   - Modelos: solo los modelos `:free` ya probados y funcionando.
   - Regla: una entrada escrita a mano en el archivo no se lee sin reinicio y sin secreto cifrado; siempre use la UI.

5. Presente los elementos en formato copiable: nombre del proveedor, tipo, URL de base, referencia a la clave en el Vault y lista exacta de modelos.
   - Regla: nunca exponga el valor de la clave.

6. Verifique que el proveedor aparezca en el catálogo (`list_models`).
   - Si no aparece, el runtime carga los providers al inicio y no se actualiza dinámicamente.
   - Regla: no reinicie el proceso principal sin OK explícito del usuario, ya que interrumpe a los agentes en producción.

7. Pruebe cada modelo a través del runtime, no solo mediante curl o proxy.
   - Use el formato `openrouter-proxy/<modelo>`.
   - Acepte solo modelos que devuelvan una respuesta válida.
   - Regla: excluya modelos con limitación de velocidad, timeout o error 400, aunque funcionen vía API directa.

8. Actualice las cadenas de agentes solo después de la verificación runtime.
   - Agregue los modelos funcionando como fallbacks.
   - Mantenga las cadenas operativas existentes hasta que el nuevo provider esté confirmado en el catálogo.
   - Regla: sin gastos; use solo modelos `:free`.

9. Mantenga el proxy en ejecución.
   - Compruebe periódicamente que el proceso esté en funcionamiento y devuelva HTTP 200.
   - Regla: si el proxy se detiene, los modelos `openrouter-proxy` se vuelvan inutilizables; no elimine los fallbacks existentes antes de confirmar la restauración.