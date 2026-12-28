---
name: Verificación y configuración de Modal
description: "Verifica y configura Modal cuando el CLI no es compatible:
  comprueba la key en el vault, usa la interfaz web para endpoints y tests, y
  valida inference y batch processing."
---

# Verificación y configuración de Modal

## Cuándo usar
Usa este procedimiento cuando el despliegue CLI de Modal encuentra problemas de
compatibilidad (p. ej. Python 3.12, entrypoints de FastAPI), o cuando necesitas probar
modelos en inference y batch processing sin apoyarte en el CLI.

## Procedimiento

1. **Verifica la Modal key en el vault**
   - Comprueba que la clave Modal esté presente en el vault del perfil de usuario.
   - Si falta, pedírsela al usuario o haz que haga el sign-in en modal.com.
   - No expongas nunca la clave en el chat.

2. **Verifica el estado de la cuenta Modal**
   - Accede a la dashboard web de Modal con la clave verificada.
   - Confirma que no haya apps o endpoints ya deployados en conflicto.

3. **Elige CLI o interfaz web**
   - Si el CLI `modal` funciona sin errores de entrypoint o de versión de Python, usa
     `modal deploy` o `modal serve`.
   - Si el CLI señala errores de compatibilidad (p. ej. « no entrypoints », Python 3.12,
     FastAPI), pasa a la interfaz web de Modal (modal.com) para crear endpoints y probar
     modelos.

4. **Crea el endpoint o la función mediante la interfaz web**
   - En la dashboard de Modal, crea el endpoint para la inferencia del modelo, el batch job
     o el embedding compartido.
   - Configura el runtime y las dependencias necesarias.

5. **Prueba el flujo end-to-end**
   - Invoca el endpoint creado y verifica que responda correctamente.
   - Si el flujo incluye OpenBot, verifica que el payload llegue y que la firma (HMAC o
     « Use the sender's secret ») esté configurada.

6. **Documenta los resultados y evalúa coste/beneficio**
   - Compara el consumo y los costes de Modal con los providers free-tier actuales.
   - Decide si aplicar Modal a nuevos flujos o limitarse al webhook ya funcional.

## Reglas
- Verifica siempre la Modal key en el vault antes de continuar → evita fallos de
  autenticación y exposición accidental de secretos.
- No uses el CLI si señala errores de entrypoint o versión de Python → el despliegue
  fallaría y exigiría workarounds complejos.
- Prefiere la interfaz web cuando el CLI no es compatible → permite probar inference y
  batch incluso sin despliegue CLI.
- No expongas nunca token ni claves en el chat → protege las credenciales de la cuenta.
- Compara costes e integración con los providers free-tier antes de extender el uso de
  Modal → evita gastos inútiles sin beneficios medibles.

## Resultado esperado y verificación
- La Modal key está verificada y activa en el perfil correcto.
- El endpoint o la función Modal está creado (mediante CLI si es compatible, si no vía web interface).
- Una llamada de prueba al endpoint devuelve respuesta 200 y el payload llega al destino.
- Los costes estimados se comparan con los providers free-tier y se documentan.
