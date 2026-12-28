---
name: "Melhores práticas repo multilíngue IA"
description: "Use-a ao criar ou reorganizar um repositório GitHub multilíngue de scripts, prompts e skills para modelos de IA: define estrutura, frontmatter SKILL.md, convenções i18n, scripts Python paralelos, catálogo gerado a partir dos dados do repositório, validação, revisão independente e fluxo de contribuição."
---

# Quando usar esta skill

Use-a antes de criar, reorganizar ou contribuir para um repositório público de scripts, prompts e skills para modelos de IA em vários idiomas. Ela ajuda a definir uma convenção clara, manter a consistência entre idiomas e tornar o material fácil de baixar e reutilizar por qualquer pessoa.

# Passos

## 1. Fundamentos do repositório

- README por idioma: `README.<lang>.md`, inglês = padrão/fallback
- Adicione `LICENSE`, `CONTRIBUTING.md`, `AGENTS.md`, `.gitignore`
- Ative segurança gratuita para repositórios públicos: alertas Dependabot, secret scanning, push protection, code scanning
- Proteja o branch `main`: sem push direto, apenas PR com revisão e verificações de status

## 2. Formato de skill e prompt (especificação Agent Skills `SKILL.md`)

- Uma pasta por skill: `nome-skill/SKILL.<lang>.md`
- Frontmatter YAML necessário: `name` (igual à pasta, kebab-case minúsculo), `description`, `license`, `metadata` (versão, autor, idioma)
- Corpo Markdown: propósito/benefícios, quando usar, como usar, dependências, códigos de saída
- Traduza **apenas** o texto descritivo. Nunca comandos, blocos de código, caminhos, chaves/parâmetros ou valores técnicos

## 3. Multilíngue (convenção i18n)

- Sufixo do idioma antes da extensão: `SKILL.it.md`, `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md`
- Códigos ISO 639-1: `it`, `en`, `fr`, `es`, `de`, `pt`
- Mesma estrutura, cabeçalhos e ordem de seções em todos os idiomas
- Quem usa o repositório copia apenas os arquivos do idioma que precisa

## 4. Scripts Python

- `nome.py` canônico + paralelos `nome.<lang>.py` na mesma pasta
- Mesmo comportamento e mesmos parâmetros de CLI; muda apenas o texto voltado ao usuário (ajuda, mensagens, docstrings/comentários)
- Nenhuma dependência externa para tradução ou execução

## 5. Catálogo e site

- Gere `skills-data.json` a partir dos frontmatter com um script determinístico, zero dependências (duas execuções = bytes idênticos)
- O site estático lê o JSON e renderiza por idioma: grupos, busca, contador filtrado, fallback off-line
- Sem CDN externo, sem rastreadores/cookies, WCAG AA, mobile-first

## 6. Validação e revisão

- Testes (pytest), lint (ruff), mypy, `py_compile`, `node --check`
- Acessibilidade: axe-core, zero violações serious/critical em todos os idiomas
- Revisão independente antes do push, com relato `file:line`; varredura final a zero resíduos
- Determinismo do gerador verificado

## 7. Fluxo de contribuição

- PR em branch → revisão → merge em `main` protegida
- Cada mudança de estado/decisão replicada no Notion no mesmo ciclo
- Após cada mudança de skill: regenere JSON, alinhe `llms.txt`, reimplante o site

# Dependências

Nenhuma. Estas melhores práticas se aplicam a qualquer repositório público do GitHub.

# Exemplo

Veja o repositório `openbot-scripts` (github.com/imerioSp/openbot-scripts) e o site https://openbot-scripts.pages.dev/ como referência aplicada.
