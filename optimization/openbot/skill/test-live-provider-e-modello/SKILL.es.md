---
name: Test live provider y modelo
description: "Verifica en pocos minutos que un provider o un modelo AI responda
  de verdad con la clave configurada: presencia de la clave, llamada mínima real,
  control de la respuesta y del nombre del modelo, gestión de IDs de modelo anómalos
  en el catálogo e informe con resultado. Úsala cuando cambies de modelo o provider,
  una clave sea sospechosa, un agente se bloquee o el catálogo muestre IDs de modelo
  extraños."
---

# Test live provider y modelo

## Objetivo

Distinguir rápido tres casos: clave faltante o equivocada, provider correcto pero modelo
erróneo o en error, o todo funcionando. Nada de tests teóricos: una llamada mínima real.

## Workflow

1. **Identifica la configuración esperada**
   - Provider exacto, id del modelo exacto (con variante eventual), cuenta conectada.
   - Cuidado con nombres parecidos: un provider puede alojar modelos con prefijo distinto. Verifica el id en el catálogo (`openbot.list_models`) antes del test.
   - **IDs anómalos en el catálogo**: si un ID aparece corrupto (prefijo alterado, caracteres raros), no corrijas los datos de inmediato. Prueba en el runtime ambas formas: a menudo llegan al mismo modelo y es solo un bug de visualización.
   - **Corrección**: en Server settings > Providers modifica solo el ID que el runtime no resuelve, por ejemplo un nombre truncado al que le falta un carácter. Deja los demás IDs sin cambios, aunque el catálogo los muestre mal.

2. **Verifica la clave**
   - Las claves y las cuentas se leen desde el OpenBot Vault o desde los providers configurados (`openbot.list_api_keys`), nunca desde el chat ni desde ficheros de texto.
   - Nunca imprimas la clave, ni siquiera parcial: reporta solo presente/ausente y la cuenta.

3. **Llamada mínima real**
   - Un prompt muy breve («responde solo OK») sobre el modelo indicado.
   - Registra: latencia, respuesta, eventual error textual completo (401/403 = clave; 404 = modelo o base URL; 429 = límite/cuota; timeout = red).
   - Controla también el contenido: un 200 con respuesta vacía (razonamiento que consume todos los tokens) es un fracaso práctico, no un OK.
   - Si existe un endpoint de listing del provider, verifica que el modelo aparezca.

4. **Test del caso de uso**
   - Una segunda llamada pequeña pero típica (p. ej. un tool call o un JSON estructurado) solo si el modelo sirve para eso.
   - Comprueba que la respuesta venga del modelo correcto: algunos gateway remapean silenciosamente a un default.

5. **Informe**
   - Resultado: OK / clave / modelo / cuota / red.
   - Provider, modelo, cuenta, latencia.
   - Si falla: el mensaje de error exacto y la corrección propuesta (nueva clave, otro modelo, otro provider, ID a corregir en Server settings > Providers).
   - Si funciona: si es buen candidato primario o solo fallback.
   - Si el catálogo muestra un ID anómalo pero el runtime responde con ambas formas, señálalo como bug de visualización: no propongas cambios en los datos.

## Reglas

- No testees contra servicios externos con efectos colaterales: solo llamadas de lectura o generación mínima.
- No pegues claves en los comandos, en los logs o en el informe.
- Si el provider está al límite del pool free, dilo: un test « fallido » por cuota no significa clave rota. Incluso un modelo "free" puede responder 429 por límite diario o cuota agotada.
- Para modelos de razonamiento, fija un budget output suficiente en el test: si no, el modelo puede gastar todos los tokens en el razonamiento y devolver contenido vacío.
- No modifiques la configuración de los providers sin confirmación explícita: en Server settings > Providers corrige solo el ID que el runtime no resuelve.

## Verificación de éxito

Existe una llamada real exitosa sobre el modelo indicado, o un error reproducido con su
causa exacta y la corrección propuesta.
