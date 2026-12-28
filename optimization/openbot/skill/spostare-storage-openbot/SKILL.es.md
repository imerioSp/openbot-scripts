---
name: Mover almacenamiento OpenBot
description: "Mueve el almacenamiento de OpenBot a otro disco de forma segura:
  cierra los procesos, verifica la copia, renombra la carpeta antigua y crea una
  junction, confirmando la ruta real antes de declarar el resultado."
---

# Mover el almacenamiento OpenBot

## Procedimiento
1. **Verifica la copia.** Copia los datos al disco nuevo con `robocopy $old $new /E /XD .venv node_modules` después de fijar `$old = Join-Path $env:USERPROFILE 'OpenBot'` y `$new = 'F:\OpenBot'`. Excluye solo cachés recreables. Comprueba el código de salida: `<8` es éxito, `>=8` no. Compara número y tamaño de los ficheros. Decisión: si faltan ficheros o el código es `>=8`, no renombres; repite la copia. Regla: una copia incompleta causa pérdida de datos, porque tras el cambio la ruta antigua ya no se lee.
2. **Cierra los procesos.** Ejecuta `Get-Process OpenBot,opencode,opencode-pty -ErrorAction SilentlyContinue`. Cierra OpenBot desde fuera (Salir) y espera al menos 30 segundos. Decisión: si el proceso actual es `opencode` o `OpenBot`, no continúes desde dentro; la sesión caería antes del cambio. Haz ejecutar los pasos desde un script externo o en el reinicio. Regla: los ficheros abiertos bloquean el renombrado y la junction.
3. **Comprueba el estado.** Ejecuta `$p = Join-Path $env:USERPROFILE 'OpenBot'; Test-Path $p; Get-Item $p | Select-Object FullName,LinkType,Target; fsutil reparsepoint query $p`. Decisión: si ya es una junction hacia la ruta nueva, para; si existe `OpenBot.old`, verifica que sea un backup; si la ruta nueva no existe o está vacía, para.
4. **Renombra la carpeta antigua.** Ejecuta `Rename-Item $p 'OpenBot.old'`. Si recibes Access Denied, vuelve al paso 2: un proceso aún mantiene los ficheros abiertos.
5. **Crea la junction.** Ejecuta `New-Item -ItemType Junction -Path $p -Target $new`. Regla: usa una junction, no una copia normal, para que la ruta Windows siga válida y los datos queden en el disco nuevo.
6. **Verifica la ruta real.** Ejecuta `Get-Item $p | Format-List FullName,LinkType,Target; fsutil reparsepoint query $p; Get-ChildItem $p | Measure-Object` y compara con `$new`. Regla: no declares el cambio hecho solo porque el comando no dio error; la copia puede estar incompleta o la ruta puede seguir siendo un directorio normal.
7. **Reabre y valida.** Abre OpenBot y revisa chats, agentes, memorias, downloads y Shared. Solo después elimina el backup con `Remove-Item (Join-Path $env:USERPROFILE 'OpenBot.old') -Recurse -Force`.
8. **Actualiza las referencias.** Busca la ruta antigua en scripts, configuraciones y variables de entorno, y sustitúyela por la nueva. Regla: una referencia antigua trae los datos de vuelta al disco local y crea dos copias divergentes.

## Cómo quiere el usuario el resultado
Responde en italiano, en un solo mensaje breve: **Ruta activa**, **Datos reales**, **Resultado de la verificación**. Si algo está bloqueado, dilo claramente e indica el paso siguiente.

## Verificación final
- `LinkType` es `Junction` y `Target` es la ruta nueva.
- Recuento y tamaño de los ficheros coherentes entre el backup y la ruta nueva.
- OpenBot se reabre y ve chats, agentes, memorias y downloads.
- Ningún proceso ni script usa aún la ruta antigua.
