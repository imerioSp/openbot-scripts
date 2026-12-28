---
name: Procesos huérfanos con alta CPU
description: Detiene y previene procesos huérfanos que saturan la CPU, reconstituyendo su causa desde los logs de sesión antes de declararlos no recuperables. Úsala cuando la CPU está al 100%, la load es alta o quedan loops activos tras un test.
---

## Procedimiento

1. **Mide e identifica los candidatos.** Ejecuta `ps -eo pid,ppid,pcpu,etimes,cmd --sort=-pcpu | head -20` y `pgrep -af 'while True'`. Considera sospechoso un proceso con CPU alta, PPID 1 (huérfano adoptado por init) y comando de loop.
   - Regla: un loop infinito no termina y no produce trabajo útil, así que no esperes a que se cierre solo.

2. **Reconstituye el origen antes de declararlo no recuperable.** Lee la hora de inicio con `ps -o lstart= -p <pid>`, luego busca el comando y ese horario en los logs de sesión de OpenCode (`/data/.config/OpenBot/logs`, directorio de sesión bajo `/tmp/opencode`), en el historial del shell y en la base de OpenCode. Compara el número de procesos con `nproc`: más procesos idénticos indican un test paralelo.
   - Regla: declara el comando no recuperable solo tras comprobar log, historial y base, y reporta qué has encontrado y qué falta.

3. **Termina de forma dirigida.** Usa `kill -TERM <pid>` y, si el proceso sigue vivo tras unos segundos, `kill -KILL <pid>`.
   - Regla: no uses `kill %N`, porque en shell no interactivas (`bash -c`) el job control no existe y el kill falla.
   - Regla: no termines procesos que no has identificado como loops huérfanos.

4. **Previene en los tests.** Lanza cada test con procesos largos bajo `timeout`, por ejemplo `timeout 20 python3 -c 'while True: pass'`; en alternativa guarda los PID de `$!` en un array y ciérralos con un trap al final.
   - Regla: no ocultes el error de cierre con `2>/dev/null`, si no los loops quedan huérfanos en silencio; comprueba siempre el exit code.

5. **Verifica la limpieza.** Ejecuta `pgrep -af <pattern>` y comprueba que los PID cerrados no aparezcan ya; vuelve a comprobar `ps` y la load.
   - Regla: verifica siempre tras el cierre, porque un kill fallido no produce error visible.

6. **Automatiza solo los casos ciertos.** En `scripts/cleanup-tmp.sh` filtra con `ps -eo pid=,ppid=,pcpu=,etimes=,cmd=`, selecciona solo los loops exactos huérfanos (PPID 1) por encima del 80% de CPU durante más de una hora y mátalos; señala todo lo demás con PID y comando, pidiendo confirmación.
   - Regla: un filtro amplio arriesga matar procesos legítimos.

7. **Haz permanente la regla.** Añade en `AGENTS.md` la obligación de usar `timeout` o los PID de `$!` y la prohibición de `kill %N` en shell no interactivas.

## Cómo quiere el resultado

Escribe en italiano, de forma concisa: primero una línea sobre lo que vas a cambiar, luego qué has hecho y encontrado. Reporta si era un loop, el origen reconstituido, la prevención aplicada y la verificación. No toques datos o archivos sin necesidad y no compartas claves ni secretos.

## Verificación

- `pgrep -af` ya no muestra los loops cerrados y ningún otro proceso ha sido tocado.
- Load y CPU vuelven a bajar.
- El filtro automático, probado con dos loops huérfanos reales, mata solo esos.