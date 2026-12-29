---
name: Geração de changelog a partir do git log
description: "Gera um rascunho de changelog lendo o histórico git (git log) entre duas referências (tags, commits ou intervalo): agrupa commits por tipo, sinaliza breaking changes e produz notas de versão em Markdown prontas para revisão. Use quando for preciso preparar um changelog ou notas de release."
---

# Geração de changelog a partir do git log

Use esta skill quando precisar preparar um changelog ou notas de versão a partir de commits git, sem inventar mudanças que não estejam no log.

## Regras básicas
- Apenas leitura no repositório: não faça commit, tag, push nem publique release.
- Não invente itens: cada ponto deve corresponder a um commit real (inclua hash curto ou referência).
- Sem segredos no conteúdo: se uma mensagem de commit contiver um segredo, oculte e reporte.
- Sem gastos nem publicação sem OK explícito.

## Procedimento

1. **Defina o intervalo.** Peça ou deduza as duas referências: início e fim (ex. `v1.2.0..HEAD`, última tag..HEAD). Confirme o branch (`git status --short`, `git log --oneline -5`).
2. **Recolha commits.** `git log --no-merges --pretty=format:'%h%x09%s%x09%an%x09%ad' --date=short <de>..<ate>`. Detalhes: `git show --name-only <hash>`. Entre tags: `git log --oneline <tag1>..<tag2>`.
3. **Agrupe mudanças.** Classifique por tipo (feat, fix, docs, refactor, test, chore, perf, security). Use prefixo Conventional Commits se houver; senão deduza pela mensagem/arquivos e marque incerteza.
4. **Destaque o importante.** Separe breaking changes (`!` ou `BREAKING CHANGE`), correções de segurança e migrações/ações necessárias.
5. **Escreva o rascunho em Markdown.** Estrutura: `## [versão] - AAAA-MM-DD`, depois `### Adicionado`, `### Corrigido`, `### Segurança`, `### Ação necessária` (só as existentes). Uma linha clara por item.
6. **Verifique.** Número de itens bate com commits relevantes, sem duplicados, data/versão corretas. Liste commits ambíguos.

## Resultado esperado
- Rascunho Markdown com o intervalo usado, seções por tipo e referências de commit.
- Lista de commits ambíguos/excluídos (merges, vazios) com motivo.

## Verificação
- Cada item aponta para um commit real do intervalo.
- Nada inventado; incertos marcados como "a confirmar".
- Nenhum commit/tag/push executado.
