---
name: Actualizaciones de paquetes Python seguras
description: "Actualiza de forma segura los paquetes Python compartidos: mapea las
  restricciones aguas arriba, actualiza solo si siguen siendo compatibles,
  restaura de inmediato en caso de rotura y cierra con import y pip check limpios.
  Si un paquete aparece instalado pero incompleto, reinstala junto el paquete
  complementario que contiene los archivos. Úsala cuando el usuario apruebe la
  actualización o la reparación de paquetes Python instalados."
---

# Actualizaciones de paquetes Python seguras

## Procedimiento

1. **Delimita el perímetro.** Verifica el entorno en uso (`python3 -m pip --version`, `python3 -c "import sys; print(sys.prefix)"`) y mantén la lista de paquetes aprobados por el usuario. Trabaja sobre el entorno de usuario o el virtualenv de la aplicación.
   - Nunca `sudo` ni paquetes de sistema, salvo petición explícita.
   - Un paquete a la vez: así sabes cuál causó un problema.

2. **Fotografía el estado actual.** Guarda el freeze en una carpeta temporal aprobada: `python3 -m pip freeze > /tmp/opencode/pip-freeze-$(date +%F-%H%M).txt`. Para cada candidato ejecuta `python3 -m pip show <pkg>` y anota versión, `Requires` y `Required-by`.
   - La versión exacta anotada es el punto de restauración: sin ella, el rollback es un acertijo.

3. **Mapea las restricciones.** Ejecuta `python3 -m pip check` para ver los conflictos ya presentes. Para cada candidato lee los paquetes que lo requieren y sus límites: `python3 -c "from importlib.metadata import requires; print(requires('<pkg>'))"` sobre los dependientes.
   - Si un dependiente fija un límite superior incompatible, no actualices: señala el bloqueo y espera.

4. **Prueba en seco.** Ejecuta `python3 -m pip install --dry-run --upgrade --upgrade-strategy only-if-needed <pkg>` y lee la lista de paquetes y versiones que serían tocados, incluidos los arrastrados.
   - Si el dry-run tocaría también paquetes no aprobados, detente y pide confirmación.
   - Antes de actualizar una librería usada por una aplicación, revisa los imports de su código (ej. `Icon` desde `mcp.types`): si el código usa la API de la versión instalada, no la actualices y declara que se queda en esa versión.

5. **Actualiza.** Ejecuta `python3 -m pip install --upgrade --upgrade-strategy only-if-needed <pkg>`, tras explicar en una línea lo que estás por cambiar.

6. **Verifica tras cada actualización.**
   - `python3 -m pip check`
   - importa cada módulo valle listado en `Required-by`: `python3 -c "import <modulo>; print(<modulo>.__version__)"`
   - ejecuta un test mínimo de la función que usa el paquete (un comando breve de la aplicación o un script de pocos segundos)
   - si la aplicación está en marcha, revisa los logs para ver nuevos traceback
   - No pases al paquete siguiente hasta que estos controles pasen.

7. **Repara instalaciones incompletas.** Si un paquete parece instalado pero faltan archivos (ej. `fastmcp` sin `fastmcp/__init__.py`), identifica el paquete complementario que los contiene (ej. `fastmcp-slim`) y reinstala ambos con `uv` en el mismo entorno.
   - Los imports que pasan no bastan: tras la reparación, vuelve a probar el arranque real de la app o del servidor y el test completo, y luego comprueba la versión resultante de los paquetes implicados.

8. **Restaura al primer error.** Si los import, los tests o `pip check` fallan, reinstala de inmediato la versión anterior: `python3 -m pip install '<pkg>==<version-anterior>'`, y repite los controles del paso 6.
   - No dejes el entorno roto para « ver si se arregla ».
   - Si la restauración no basta, reinstala los paquetes tocados por el freeze guardado y señala lo ocurrido.

9. **Cierra con la verificación global.** `python3 -m pip check` debe estar limpio, todos los módulos principales deben importar y, si existe un comando de arranque, ejecútalo unos segundos. Elimina los archivos temporales creados, conservando el freeze si puede servir.

## Cómo entregar el resultado
- Tabla breve: paquete, versión anterior → nueva (o restaurada), resultado.
- Una línea por cada paquete bloqueado, con el motivo (ej. « requiere < X ») y cuándo podrá actualizarse.
- Concluye con el resultado final: `pip check` limpio y módulos importados sin errores.

## Reglas
- Nunca muestres claves ni secretos, también cuando los paquetes conciernan a proveedores.
- No desinstales ni elimines entornos para resolver un conflicto: actualiza, reinstala o restaura.
- Un salto de versión mayor es un cambio separado: pide aprobación antes de aplicarlo.
