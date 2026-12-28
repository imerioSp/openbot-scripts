---
name: "Buenas prácticas repo multilingüe IA"
description: "Úsala cuando crees o reorganices un repositorio GitHub multilingüe de scripts, indicaciones y habilidades para modelos de IA: define estructura, frontmatter SKILL.md, convenciones i18n, scripts Python en paralelo, catálogo generado a partir de los datos del repositorio, validación, revisión independiente y flujo de contribución."
---

# Cuándo usar esta habilidad

Úsala antes de crear, reorganizar o contribuir a un repositorio público de scripts, indicaciones y habilidades para modelos de IA en varios idiomas. Te ayuda a definir una convención clara, mantener la coherencia entre idiomas y hacer que el material sea fácil de descargar y reutilizar para cualquiera.

# Pasos

## 1. Fundamentos del repositorio

- README por idioma: `README.<lang>.md`, inglés = predeterminado/fallback
- Añade `LICENSE`, `CONTRIBUTING.md`, `AGENTS.md`, `.gitignore`
- Activa seguridad gratuita para repositorios públicos: alertas Dependabot, secret scanning, push protection, code scanning
- Protege la rama `main`: sin push directo, solo PR con revisión y verificaciones de estado

## 2. Formato de habilidad e indicación (especificación Agent Skills `SKILL.md`)

- Una carpeta por habilidad: `nombre-habilidad/SKILL.<lang>.md`
- Frontmatter YAML requerido: `name` (igual que la carpeta, kebab-case minúscula), `description`, `license`, `metadata` (version, author, language)
- Cuerpo Markdown: propósito/beneficios, cuándo usar, cómo usar, dependencias, códigos de salida
- Traduce **solo** el texto descriptivo. Nunca comandos, bloques de código, rutas, claves/parámetros o valores técnicos

## 3. Multilingüe (convención i18n)

- Sufijo de idioma antes de la extensión: `SKILL.it.md`, `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md`
- Códigos ISO 639-1: `it`, `en`, `fr`, `es`, `de`, `pt`
- Misma estructura, encabezados y orden de secciones en todos los idiomas
- Quien use el repositorio copia solo los archivos del idioma que necesita

## 4. Scripts Python

- `nombre.py` canónico + paralelos `nombre.<lang>.py` en la misma carpeta
- Mismo comportamiento y mismos parámetros CLI; solo cambia el texto dirigido al usuario (ayuda, mensajes, docstrings/comentarios)
- Ninguna dependencia externa para traducción o ejecución

## 5. Catálogo y sitio

- Genera `skills-data.json` a partir de los frontmatter con un script determinista, cero dependencias (dos ejecuciones = bytes idénticos)
- El sitio estático lee el JSON y renderiza por idioma: grupos, búsqueda, contador filtrado, fallback sin conexión
- Sin CDN externo, sin rastreadores/cookies, WCAG AA, mobile-first

## 6. Validación y revisión

- Pruebas (pytest), lint (ruff), mypy, `py_compile`, `node --check`
- Accesibilidad: axe-core, cero violaciones serious/critical en todos los idiomas
- Revisión independiente antes del push, con reporte `file:line`; barrido final a cero residuos
- Determinismo del generador verificado

## 7. Flujo de contribución

- PR en rama → revisión → merge en `main` protegida
- Cada cambio de estado/decisión replicado en Notion en el mismo ciclo
- Después de cada cambio de habilidad: regenera JSON, alinea `llms.txt`, vuelve a desplegar el sitio

# Dependencias

Ninguna. Estas buenas prácticas se aplican a cualquier repositorio público de GitHub.

# Ejemplo

Véase el repositorio `openbot-scripts` (github.com/imerioSp/openbot-scripts) y el sitio https://openbot-scripts.pages.dev/ como referencia aplicada.
