---
name: "Bonnes pratiques repo multilingue IA"
description: "Utilisez-la lorsque vous créez ou réorganisez un dépôt GitHub multilingue de scripts, invites et compétences pour modèles IA : définit la structure, le frontmatter SKILL.md, les conventions i18n, les scripts Python parallèles, le catalogue généré à partir des données du dépôt, la validation, la revue indépendante et le flux de contribution."
---

# Quand utiliser cette compétence

Utilisez-la avant de créer, réorganiser ou contribuer à un dépôt public de scripts, invites et compétences pour modèles IA en plusieurs langues. Elle vous aide à définir une convention claire, à maintenir la cohérence entre les langues et à rendre le matériel facile à télécharger et à réutiliser par tous.

# Étapes

## 1. Fondations du dépôt

- README par langue : `README.<lang>.md`, anglais = défaut/fallback
- Ajoutez `LICENSE`, `CONTRIBUTING.md`, `AGENTS.md`, `.gitignore`
- Activez la sécurité gratuite pour les dépôts publics : alertes Dependabot, secret scanning, push protection, code scanning
- Protégez la branche `main` : pas de push direct, uniquement des PR avec revue et vérifications de statut

## 2. Format compétence et prompt (spécification Agent Skills `SKILL.md`)

- Un dossier par compétence : `nom-competence/SKILL.<lang>.md`
- Frontmatter YAML requis : `name` (identique au dossier, kebab-case minuscule), `description`, `license`, `metadata` (version, author, language)
- Corps Markdown : objectif/bénéfices, quand l'utiliser, comment l'utiliser, dépendances, codes de sortie
- Traduisez **uniquement** le texte descriptif. Jamais les commandes, blocs de code, chemins, clés/paramètres ou valeurs techniques

## 3. Multilingue (convention i18n)

- Suffixe de langue avant l'extension : `SKILL.it.md`, `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md`
- Codes ISO 639-1 : `it`, `en`, `fr`, `es`, `de`, `pt`
- Même structure, mêmes titres et ordre des sections dans toutes les langues
- Toute personne utilisant le dépôt copie uniquement les fichiers de la langue dont elle a besoin

## 4. Scripts Python

- `nom.py` canonique + parallèles `nom.<lang>.py` dans le même dossier
- Même comportement et mêmes paramètres CLI ; seul le texte destiné à l'utilisateur change (aide, messages, docstrings/commentaires)
- Aucune dépendance externe pour la traduction ou l'exécution

## 5. Catalogue et site

- Générez `skills-data.json` à partir des frontmatter avec un script déterministe, zéro dépendance (deux exécutions = octets identiques)
- Le site statique lit le JSON et rend par langue : groupes, recherche, compteur filtré, fallback hors ligne
- Aucun CDN externe, aucun traceur/cookie, WCAG AA, mobile-first

## 6. Validation et revue

- Tests (pytest), lint (ruff), mypy, `py_compile`, `node --check`
- Accessibilité : axe-core, zéro violation serious/critical dans toutes les langues
- Revue indépendante avant le push, avec signalement `file:line` ; balayage final à zéro résidu
- Déterminisme du générateur vérifié

## 7. Flux de contribution

- PR sur branche → revue → merge sur `main` protégé
- Chaque changement d'état/décision répliqué sur Notion dans le même cycle
- Après chaque changement de compétence : régénérez le JSON, alignez `llms.txt`, redéployez le site

# Dépendances

Aucune. Ces bonnes pratiques s'appliquent à tout dépôt GitHub public.

# Exemple

Voir le dépôt `openbot-scripts` (github.com/imerioSp/openbot-scripts) et le site https://openbot-scripts.pages.dev/ comme référence appliquée.
