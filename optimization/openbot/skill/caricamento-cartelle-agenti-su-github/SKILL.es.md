---
name: Carga de carpetas de agentes en GitHub
description: "Sube carpetas de scripts de los agentes a GitHub de forma segura:
  verifica secretos y tracking git antes del commit y el push."
---

# Carga de carpetas de agentes en GitHub

## Procedimiento

1. **Inspecciona cada carpeta y archivo a añadir** (`find <repo>/... -type f | head -100; echo ---; ls -la <repo>`): busca secretos reales (`.env*`, `client_secret*.json`, `*secrets*.json`, `*token*.json`, `*embeddings*.json`, claves OAuth, ID de cuenta) y datos personales incluso en sidecar JSON de gran tamaño.
   - Regla: revisa primero cada carpeta y archivo en busca de secretos reales — un secreto commiteado permanece en el historial del repo incluso tras la eliminación.
2. **Verifica que las reglas de ignore cubran todos los archivos sensibles**: actualiza `.gitignore` en local (ej. `client_secret*.json`, `*embeddings*.json`, se añaden a `.env*`, `*secrets*.json`, `*token*.json`) sin commitear nunca los archivos sensibles.
3. **Comprueba qué ya está en tracking** (`git ls-files`, `git status`): archivos con secretos podrían haber sido trazados por commits anteriores y las reglas de ignore no los excluyen retroactivamente.
   - Regla: verifica siempre qué está en tracking antes de commitear y hacer push — un archivo ya trazado escapa a las reglas de ignore.
4. **Saca del tracking los archivos sensibles** (`git rm --cached <file>`) antes de commitear y hacer push, teniéndolos solo en local y **sin borrarlos del disco**.
   - Regla: `--cached` quita solo del índice; sin él borrarías datos que deben quedar locales.
5. **Añade las carpetas seguras** (solo `SKILL.md` + scripts `.py`, ningún secreto hardcodeado en los scripts): `git add <carpetas>`, commit por grupo lógico (ignore, carpetas, eliminaciones), push en la branch indicada.
   - Regla: commits separados para cambios de seguridad, añadidos y eliminaciones — hace la historia verificable.
6. **No commitees sin petición explícita del usuario** en repos compartidos: prepara los cambios locales, explica qué carpetas son genéricas/seguras, y espera el sí.
   - Regla: en repos compartidos el commit requiere autorización explícita — evita push no acordados.

## Resultado y verificación

- Commits pusheados conteniendo solo carpetas de agentes seguras, con un `.gitignore` que cubre los patrones sensibles y archivos secretos sacados del tracking.
- Verificación final: `git ls-files | grep -E 'env|secret|token|embed'` no muestra archivos sensibles en tracking; los archivos sensibles siguen existiendo en local (`ls` los encuentra) y no están borrados del disco; ningún secreto hardcodeado en los scripts añadidos.