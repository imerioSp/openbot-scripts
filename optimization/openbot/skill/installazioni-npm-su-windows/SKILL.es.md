---
name: Instalaciones npm en Windows
description: Instala paquetes npm en Windows evitando el bloqueo de la policy de
  ejecución de PowerShell usando npm.cmd, actualizando package.json y
  package-lock.json.
---

# Instalaciones npm en Windows

## Cuándo usar
Cuando necesitas instalar o actualizar dependencias npm en Windows y el comando `npm` falla por la policy de ejecución de PowerShell, incluso con derechos de administrador.

## Procedimiento
1. Colócate en la carpeta del proyecto (repo target).
2. Usa siempre `npm.cmd` en lugar de `npm`:
   - dependencia normal: `npm.cmd install <paquete>`
   - devDependency: `npm.cmd install <paquete> --save-dev`
   - versión específica: `npm.cmd install <paquete>@<versión>`
3. Espera a que termine y verifica que `package.json` y `package-lock.json` estén actualizados.
4. Comprueba la instalación con `npm.cmd ls <paquete>` o inspeccionando `node_modules`.

## Reglas
- No uses el comando `npm` estándar cuando la policy PowerShell lo bloquea; usa directamente `npm.cmd`.
- No modifiques credenciales ni cuentas; limítate a instalar y actualizar los manifests.
- Las vulnerabilidades preexistentes no se tocan salvo solicitud explícita.

## Verificación del resultado
- El paquete aparece en `package.json` (y en `devDependencies` si se pidió).
- `package-lock.json` está actualizado.
- `npm.cmd ls <paquete>` confirma la versión instalada.