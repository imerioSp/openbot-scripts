---
name: Limpieza segura de archivos viejos
description: Libera espacio en un servidor Linux eliminando de forma segura carpetas
  y cachés con al menos 5 días y checkout Git principales ya pusheados y
  reconstruibles. Úsala cuando el disco esté lleno o para una limpieza periódica
  de /tmp, worktree y cachés, sin tocar archivos en uso ni datos no guardados.
---

# Limpieza segura de archivos viejos

## Procedimiento

1. **Mide antes de tocar nada.** Ejecuta `df -h` y anota espacio usado/libre y porcentaje; después `du -sh <zona>` sobre las zonas candidatas. Sin la medida inicial no puedes demostrar cuánto has liberado.
2. **Lista las zonas candidatas**, normalmente: `/tmp`, worktree bajo `/tmp/opencode`, cachés de npm (`_cacache`, `_npx`), otras cachés de paquetes. No amplíes a otras zonas sin motivo.
3. **Para cada carpeta verifica las condiciones antes de eliminarla.** Si falta una sola, saltala.
   - **Más vieja de 5 días** (umbral mínimo): comprueba la fecha de modificación, p. ej. `find <dir> -maxdepth 0 -mmin +7200`. Una carpeta modificada recientemente puede seguir activa.
   - **No abierta por procesos**: usa `lsof +D <dir>` o `fuser -m <dir>`. Si algún proceso la tiene abierta, saltala aunque sea vieja.
   - **Ningún cambio de Git sin guardar**: si es un worktree, `git -C <dir> status --porcelain`. Si la salida no está vacía, saltala.
4. **Checkout Git principales: elimínalos también si son más recientes de 5 días, siempre que ya estén pusheados en GitHub.** Verifica todas las condiciones: sin uso, limpios (`git status --porcelain` vacío), sin stash (`git stash list` vacío), ramas y tags todos presentes en el remoto (compara `git branch -vv` y `git tag` con `git ls-remote`), ningún archivo sensible (secretos, `.env`, claves, bases de datos). Si falta una condición, saltalo; un repo con commits solo locales o con stash queda bajo la regla de los 5 días.
5. **Nunca toques las copias de trabajo de otros agentes con cambios sin guardar**, aunque sean muy viejas: son datos irrecuperables. **Nunca elimines archivos o carpetas de las competencias ni el archivo de instrucciones del agente**: excluye cualquier nombre que empiece por `skill` (incluidos borradores, versiones viejas o superadas) y el archivo de instrucciones del agente (p. ej. `AGENTS.md`); si una competencia ya no sirve, desactívala o actualízala en lugar de eliminarla, porque eliminarla quita capacidades necesarias a los agentes. Excluye siempre también navegadores de prueba (`ms-playwright`, `puppeteer`, Chrome headless), bases de datos, configuraciones, secretos, workspace de los agentes y archivos de respaldo. No los toques ni aunque sean viejos: sirven a los tools o solo son reversibles si se conservan.
6. **Conserva las cachés `uv` y `pip` recientes** (archivos de menos de 5 días): se regeneran solas pero ralentizarían las próximas instalaciones.
7. **Pide confirmación por lo que es ambiguo o grande.** Si una carpeta supera unos 1 GB, es un archivo o no sabes qué contiene, reportala al usuario y espera el visto bueno antes de eliminarla.
8. **Elimina solo las carpetas confirmadas**: `rm -rf <dir>` una a una, nunca con un glob amplio. Para las cachés puedes eliminar solo los archivos viejos: `find <cache> -type f -mmin +7200 -delete`. Para un worktree de Git usa `git worktree remove <dir>` en vez de `rm -rf`, así los metadatos de Git siguen siendo coherentes.
9. **Si la limpieza está automatizada, actualiza la routine y los scripts existentes** en lugar de crear nuevos: dos versiones con umbrales distintos seguirían eliminando con la regla equivocada. Alinea el umbral a 5 días. Tras la modificación verifica la sintaxis del script (p. ej. `bash -n <script>`) antes de reactivar la routine.
10. **Mide después.** Vuelve a ejecutar `df -h`, calcula los MB/GB liberados y verifica que los procesos en marcha sigan funcionando.

## Cómo quiere el resultado el usuario

- Respuesta breve en español con una tabla: zona, cuánto liberado.
- Línea final con el disco antes/después (p. ej. de 60 % a 52 %, GB usados y libres).
- Lista explícita de las carpetas saltadas, cada una con el motivo (en uso, cambios de Git sin guardar, demasiado reciente, respaldo a conservar).
- Aviso si el disco sigue por encima del 75 %.

## Cómo comprobar

- `df -h` muestra realmente el aumento esperado de espacio libre.
- Los procesos que usaban las carpetas saltadas siguen activos.
- Los worktree y copias de trabajo conservados siguen teniendo sus cambios de Git, incluidas las de otros agentes.
- Cada carpeta saltada aparece en el informe con una motivación.
- El script actualizado pasa el control de sintaxis (`bash -n`).
