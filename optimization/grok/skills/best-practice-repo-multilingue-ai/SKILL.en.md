---
name: "Best practice multilingual AI repo"
description: "Use it when creating or reorganizing a multilingual GitHub repository of scripts, prompts and skills for AI models: defines structure, SKILL.md frontmatter, i18n conventions, parallel Python scripts, repo-data-driven catalog, validation, independent review and contribution flow."
---

# When to use this skill

Use it before creating, reorganizing or contributing to a public repository of scripts, prompts and skills for AI models in multiple languages. It helps you define a clear convention, maintain consistency across languages, and make the material easy to download and reuse for anyone.

# Steps

## 1. Repository foundations

- README per language: `README.<lang>.md`, English = default/fallback
- Add `LICENSE`, `CONTRIBUTING.md`, `AGENTS.md`, `.gitignore`
- Enable free security for public repos: Dependabot alerts, secret scanning, push protection, code scanning
- Protect the `main` branch: no direct push, only PRs with review and status checks

## 2. Skill and prompt format (Agent Skills `SKILL.md` spec)

- One folder per skill: `skill-name/SKILL.<lang>.md`
- Required YAML frontmatter: `name` (same as folder, lowercase kebab-case), `description`, `license`, `metadata` (version, author, language)
- Markdown body: purpose/benefits, when to use, how to use, dependencies, exit codes
- Translate **only** descriptive text. Never commands, code blocks, paths, keys/parameters or technical values

## 3. Multilingual (i18n convention)

- Language suffix before extension: `SKILL.it.md`, `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md`
- ISO 639-1 codes: `it`, `en`, `fr`, `es`, `de`, `pt`
- Same structure, headings and section order in all languages
- Anyone using the repo copies only the files of the language they need

## 4. Python scripts

- `nome.py` canonical + parallels `nome.<lang>.py` in the same folder
- Same behavior and same CLI parameters; only user-facing text changes (help, messages, docstrings/comments)
- No external dependencies for translation or execution

## 5. Catalog and site

- Generate `skills-data.json` from frontmatter with a deterministic script, zero dependencies (two runs = byte identical)
- The static site reads the JSON and renders per language: groups, search, filtered counter, offline fallback
- No external CDN, no trackers/cookies, WCAG AA, mobile-first

## 6. Validation and review

- Tests (pytest), lint (ruff), mypy, `py_compile`, `node --check`
- Accessibility: axe-core, zero serious/critical violations across all languages
- Independent review before push, with `file:line` reporting; closing sweep to zero residuals
- Generator determinism verified

## 7. Contribution flow

- PR on branch → review → merge on protected `main`
- Every status change/decision replicated on Notion in the same cycle
- After every skill change: regenerate JSON, align `llms.txt`, redeploy the site

# Dependencies

None. These best practices apply to any public GitHub repository.

# Example

See the `openbot-scripts` repository (github.com/imerioSp/openbot-scripts) and the site https://openbot-scripts.pages.dev/ as applied reference.
