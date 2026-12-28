---
name: Mantenimiento de rendimiento del PC
description: "Ejecuta el mantenimiento del rendimiento del PC Windows: mide la RAM y el espacio en C y F, identifica el disco físico detrás de cada letra, limpia solo temp y cache regenerables y mueve a F únicamente datos fríos, dejando una junction y verificando la copia. No toca datos en uso, archivos del sistema ni la microSD E; el pagefile se queda en C. Úsala cuando haya que liberar espacio o controlar RAM y discos, también como rutina periódica."
---

# Mantenimiento de rendimiento del PC

## Procedimiento

1. **Mide C y F e identifica los discos.**
```powershell
$os = Get-CimInstance Win32_OperatingSystem
[math]::Round($os.TotalVisibleMemorySize/1MB,2)  # RAM totale GB
[math]::Round($os.FreePhysicalMemory/1MB,2)      # RAM libre GB
Get-Volume -DriveLetter C,F | Select DriveLetter,FileSystemLabel,Size,SizeRemaining
Get-Process | Sort WorkingSet64 -Descending | Select -First 10 Name,@{n='MB';e={[math]::Round($_.WorkingSet64/1MB)}}
Get-Volume -DriveLetter F | Get-Partition | Get-Disk | Select Number,FriendlyName,BusType
```
- No leas ni midas E: es una microSD, cada acceso la consume y la ralentiza.
- Antes de mover datos a otra unidad, verifica qué disco físico hay detrás de la letra: F puede ser un disco virtual cuyo archivo reside en la microSD, lentísimo y en riesgo de desgaste.
- Registra los valores iniciales antes de cada modificación para calcular el espacio liberado.

2. **Identifica los candidatos.**
- Limpieza: `$env:TEMP`, `C:\Windows\Temp`, cache de navegadores y herramientas, cache de paquetes, vistas previas, actualizaciones ya instaladas. Solo contenido regenerable.
- Movimiento a F: solo datos fríos, es decir archivo, backup, documentos viejos e instaladores ya descargados que ningún proceso usa.
- Nunca muevas a F cache, temp, perfiles de navegador, programas instalados o pagefile: el pagefile se queda en C.
- No tocar: datos OpenBot en uso, archivos del sistema, programas instalados, drivers, datos personales, disco E.
- Si un archivo está bloqueado o pertenece a un proceso activo, salta: forzar la eliminación corrompe el estado de la aplicación.

3. **Limpia.**
- Cierra o pide cerrar las apps no necesarias.
- Usa `Remove-Item -Recurse -Force -ErrorAction SilentlyContinue` solo dentro de las carpetas temp/cache identificadas.
- No uses `-Force` sobre carpetas del sistema o rutas no verificadas.
- Comprueba el resultado y suma los bytes liberados.

4. **Mueve a F solo datos fríos, con junction.**
- Confirma que la carpeta no la use un proceso activo: si está en uso, detén la copia y deja todo intacto en vez de forzar.
- Comprueba que F tenga suficiente espacio libre.
- Calcula el tamaño: `Get-ChildItem <src> -Recurse -Force | Measure-Object Length -Sum`.
- Copia preservando atributos: `robocopy <src> <dst> /E /COPY:DAT /DCOPY:DAT /R:1 /W:1`.
- Verifica número de archivos y tamaño total (o hash) entre origen y destino. Si difieren, detente y deja todo como está: sin copia idéntica no puedes volver atrás.
- Renombra el original a `<nome>.old` y crea el enlace: `New-Item -ItemType Junction -Path <src> -Target <dst>`.
- Verifica que la ruta original funcione y que los datos sean legibles.
- Elimina `.old` solo tras el ok del usuario: es la red de seguridad.

5. **Registro y resumen.**
- Escribe el detalle (valores iniciales y finales, acciones, errores) en el log en F, reutilizando el archivo existente si lo hay.
- No escribas credenciales, claves ni datos personales en el log.
- Manda un solo mensaje breve: RAM total y libre, espacio libre en C y F, espacio liberado, qué se movió o se saltó.

6. **Reinicio.**
- Si hace falta un reinicio, propónlo y explica por qué: no reinicies por tu cuenta porque interrumpes el trabajo del usuario.
- Tras el reinicio, lee el log y confirma el resultado antes de declarar el trabajo terminado.

7. **Periodicidad, solo si se pide.**
- Registra una tarea planificada cada 12 horas, por ejemplo con `Register-ScheduledTask` y `New-ScheduledTaskTrigger -Once ... -RepetitionInterval (New-TimeSpan -Hours 12)`, con los privilegios adecuados.
- Haz ejecutar el script de forma no interactiva y con log en F.
- Al terminar verifica con `Get-ScheduledTask` y `Get-ScheduledTaskInfo` que la tarea exista y que el resultado sea `0`.

## Cómo quiere el resultado
- Un solo mensaje en italiano, breve: valores medidos, espacio liberado, acciones hechas y cosas saltadas.
- El detalle técnico queda en el log en F.
- Ninguna modificación irreversible sin ok: nada de reinicio automático, nada de borrar la copia `.old`.
- En F mantén solo datos fríos; los datos vivos y el pagefile se quedan en C.
- Excluye siempre E.

## Verificación
- Relee el log y comprueba que no contenga errores.
- Comprueba que cada junction apunte al destino y que la ruta original sea accesible.
- Reconcilia RAM y espacio libre en C y F: el delta debe corresponder a lo reportado.
- Si un paso falló, decláralo y deja el sistema en su estado anterior.