# Multilingual convention (openbot-scripts)

This document defines the convention for making the repository multilingual. It is the reference for anyone preparing or updating translations.

## Supported languages

Language codes (ISO 639-1) used in file names:

- `it` — Italian
- `en` — English
- `fr` — French
- `es` — Spanish
- `de` — German
- `pt` — Portuguese

## Convention for Markdown files (skills and documents)

- Translated Markdown files use the language suffix before the extension: `NAME.<lang>.md`.
- For skills the convention is: `SKILL.it.md`, `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md` (in the same folder as the skill).
- Keep the same structure as the original file: same headings, frontmatter, lists and section order.
- Translate only the descriptive text. **Do not translate** commands, code blocks, paths, file names, keys/parameters and technical values.

## Convention for Python scripts

- Every Python file carries its language suffix: `name.it.py` is the canonical Italian version (covered by the tests), `name.en.py`, `name.fr.py`, `name.es.py`, `name.de.py`, `name.pt.py` are the parallel translations in the same folder.
- Scripts in different languages must have the same behaviour and the same parameters; only the user-facing text changes (command-line help, messages, docstrings/comments) in the matching language.
- Do not introduce external dependencies for translation or execution: scripts stay usable as they are.

## How to integrate (for repo users)

- Pick the language you want and copy only the files with that suffix (plus any common files needed).
- Example: to use a skill in French, copy `SKILL.fr.md`; to use a script in Spanish, copy `name.es.py` (or `name.it.py` for the canonical Italian version).
- There is no need to copy the versions in other languages.

## Practical rules

- Do not delete existing files (in particular files/folders whose name starts with `skill`).
- When adding a new language, use the ISO 639-1 code listed above and keep the same file base name.
- When in doubt about the form of a technical term, prefer clarity and consistency with the other files in the same language.
