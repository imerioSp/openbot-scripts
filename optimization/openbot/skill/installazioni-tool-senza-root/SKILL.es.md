---
name: Instalación de herramientas sin root
description: Instala herramientas y paquetes en un servidor sin root usando micromamba
  en espacio de usuario y wrappers en un directorio ya en el PATH. Úsala cuando
  sudo falta o no está disponible y se necesitan herramientas como poppler, qpdf,
  ghostscript, zip, Java o epubcheck.
---

## Procedimiento

1. **Comprueba los privilegios.** Ejecuta `id -u` y `command -v sudo`. Si no eres root y `sudo` falta o no funciona, procede solo en espacio de usuario. Regla: no propongas ni intentes `sudo apt install` cuando sudo no existe, porque falla y hace perder tiempo.

2. **Elige los directorios de destino.** Mantén los entornos bajo un directorio dedicado (ej. `/data/tools`) y los binarios expuestos en un directorio ya en el `PATH` (ej. `/data/.local/bin`). Comprueba con `echo "$PATH"` y crea los directorios faltantes con `mkdir -p`. Regla: no uses `export PATH=...` en una sesión, porque no sobrevive a la sesión siguiente.

3. **Instala o reutiliza micromamba.** Si no hay, descarga el binario estático (`curl -Ls https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xvj bin/micromamba`) y ponlo en `/data/.local/bin`, así es alcanzable sin activación. Regla: micromamba no requiere root, a diferencia de apt.

4. **Crea un entorno por familia de herramientas.** Ejemplo: `micromamba create -p /data/tools/pdfenv -c conda-forge poppler qpdf ghostscript zip openjdk -y`. Regla: no instales en el base, porque un paquete roto compromete a todos los demás.

5. **Expón los comandos.** Para cada binario necesario, crea un wrapper o un symlink en `/data/.local/bin` que apunte al ejecutable del entorno (ej. vía `micromamba run -p /data/tools/pdfenv <cmd>` o ruta absoluta). Regla: en los wrappers define las variables necesarias (ej. `JAVA_HOME`), porque las herramientas standalone a menudo no encuentran el intérprete.

6. **Gestiona las herramientas standalone.** Para programas distribuidos como archivo (ej. epubcheck): descomprime bajo `/data/tools/<nombre>` y crea un wrapper en `/data/.local/bin` que invoque el script o el jar con el intérprete del entorno. Regla: no copies solo el jar, porque pierde las bibliotecas de soporte que están al lado.

7. **Verifica cada herramienta antes de declarar la instalación.** Ejecuta la opción de versión propia de cada una (`--version`, `-v`, `-version`). Regla: captura también stderr y comprueba el código de salida, porque muchas herramientas imprimen la versión en stderr o salen con código distinto de cero.

8. **Haz una prueba funcional mínima.** Ej. `pdfinfo` sobre un PDF, `qpdf --check`, `gs -v`, `zip -v`, `epubcheck` sobre un EPUB válido. Regla: la sola presencia del binario no prueba que las bibliotecas compartidas estén resueltas.

9. **Documenta.** Anota en `AGENTS.md` o en un README las rutas del entorno, los wrappers creados y el comando de verificación, para que las sesiones siguientes no repitan el descubrimiento.

## Formato del resultado

- Responde en italiano, de forma concisa.
- Antes de cada modificación explica en una línea qué harás.
- Enumera las herramientas instaladas con ruta y versión verificada.
- Señala lo que falta o lo que requiere de todos modos una acción de sistema, sin pedir instalaciones de sistema.
- No muestres claves, tokens ni secretos.

## Verificación final

- `command -v <herramienta>` resuelve en `/data/.local/bin`.
- `<herramienta> --version` (o la opción equivalente) devuelve la versión esperada.
- Un comando real representativo funciona (ej. generar o validar un archivo).
- Repitiendo los comandos en un nuevo shell la herramienta sigue alcanzable, señal de que el PATH persistente y los wrappers son correctos.