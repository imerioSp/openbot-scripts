---
name: Extensión de disco LVM en línea
description: Extiende en línea una partición y un volumen lógico LVM en Linux
  cuando el disco tiene espacio no asignado y el filesystem puede crecer sin
  reinicio. Usa backup GPT, growpart, pvresize y lvextend con crecimiento del
  filesystem, verificando VG/LV y espacio libre antes y después.
---

# Extensión de disco LVM en línea

## Cuándo usarla
Servidor Linux con disco lleno pero espacio no asignado después de la última partición, con LVM y filesystem ampliable en línea. Si el volume group tiene espacio libre, salta la partición; si no tienes acceso root/sudo o los dispositivos no son visibles, detente y pide acceso al host.

## Procedimiento
1. Verifica el contexto y el acceso.
   - Ejecuta `df -hT`, `lsblk -f`, `findmnt /`, `pvs`, `vgs`, `lvs`.
   - Regla: anuncia en una línea el objetivo y la acción antes de las modificaciones, porque evita errores en sistemas compartidos.
   - Regla: confirma que el filesystem a crecer está montado y que el VG tiene espacio libre; si lo tiene, usa `lvextend -l +100%FREE -r <LV>` y salta los pasos de partición, porque no hace falta tocar la tabla.
   - Regla: si `lvs` muestra dos líneas para el mismo LV, puede ser un LV lineal con más segmentos; verifica con `lvdisplay` antes de llamarlo error.
   - Regla: si no eres root/sudo o `/dev/mapper` y los discos no son visibles, no procedas: desde un contenedor no puedes modificar el host.
2. Backup y alineación GPT.
   - Si el disco es más grande que la tabla guardada, guarda primero: `sfdisk -d /dev/<disk> > /root/<disk>-sfdisk-<timestamp>.txt`, `sgdisk --backup=/root/<disk>-gpt-<timestamp>.bin /dev/<disk>`, `sgdisk --print=/dev/<disk> > /root/<disk>-gpt-print-<timestamp>.txt`.
   - Luego `sgdisk -e /dev/<disk>` para mover el backup GPT al final del disco, y `partprobe /dev/<disk>` o `partx -u /dev/<disk>`.
   - Regla: hazlo antes de growpart, porque un backup GPT viejo puede hacer que el kernel perciba menos espacio del que hay.
   - Regla: si el hipervisor lo permite, crea un snapshot antes; los backups locales reducen el riesgo, no lo sustituyen.
3. Haz crecer la partición.
   - Usa `growpart /dev/<disk> <numero-partizione>` para la última partición adyacente al espacio libre; verifica con `lsblk` que el espacio esté realmente después de esa partición.
   - Regla: usa la herramienta de crecimiento en vez de un editor interactivo, porque es más seguro y evita escrituras múltiples de la tabla.
   - Regla: si la partición no es la última o el espacio libre no es contiguo, detente: no es posible extenderla simplemente.
4. Actualiza el volumen físico.
   - Ejecuta `pvresize /dev/<disk><partizione>`.
   - Regla: usa la partición existente como PV, no el disco entero, salvo configuración correcta; verifica con `pvs`.
5. Haz crecer el volumen lógico y el filesystem.
   - Identifica el LV con `lvs` o `lvdisplay` y usa la ruta completa, por ejemplo `/dev/mapper/<vg>-<lv>` o `/dev/<vg>/<lv>`.
   - Ejecuta `lvextend -l +100%FREE -r /dev/mapper/<vg>-<lv>`.
   - Regla: `-r` inicia el crecimiento del filesystem; úsalo solo si el filesystem soporta resize en línea. Si no lo soporta, extiende el LV y luego usa el comando de resize adecuado al filesystem, verificándolo antes.
   - Regla: si después de `pvresize` el VG tiene espacio libre cero, no fuerces: se necesita un disco nuevo como PV o un disco virtual más grande.
6. Verifica el resultado.
   - Ejecuta `df -hT <montatura>`, `lsblk`, `pvs`, `vgs`, `lvs`, `findmnt <montatura>`.
   - Comprueba que el filesystem y el LV sean más grandes, que el VG tenga el espacio esperado y que el montaje siga activo sin reinicio ni restart de servicios/contenedores.
   - Regla: no consideres el trabajo hecho solo si `df` cambia: verifica también `lvs` y `vgs`.
   - Ejecuta `sgdisk -v /dev/<disk>` para controlar la tabla; un aviso sobre partición no alineada a 2048 sectores no bloquea si no hay LUKS, pero para cifrado futuro conviene realinear.

## Resultado requerido
Partición, PV, LV y filesystem extendidos en línea, montaje funcionando, ningún reinicio. Suministra valores antes/después, comandos usados, backups creados y advertencias sobre espacio VG residual, alineación y número de segmentos LV.
