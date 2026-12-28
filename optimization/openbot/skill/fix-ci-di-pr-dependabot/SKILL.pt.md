---
name: Correção do CI de uma PR do Dependabot
description: Corrige o CI vermelho de uma PR do Dependabot (audit npm, conflitos
  com main, branch errado) trabalhando sempre no head branch da PR, com fix
  mínimos, sem downgrade breaking e verificação local antes do push.
---

## Procedimento

1. Inspecione a PR antes de tocar em qualquer coisa: `gh pr view <n> --json headRefName,mergeable,mergeable_state,statusCheckRollup` e `gh pr diff <n>`. Trabalhe apenas no head branch da PR: um fix em um branch novo não atualiza a PR.
2. Vá para o head branch com `gh pr checkout <n>`.
3. Identifique o step vermelho (check ou log do job). Se for o audit, reproduza com `npm audit --audit-level=high`.
4. Antes de corrigir um advisory, verifique se ele já existe na main (`git fetch origin main`, depois audit na main). Se existir, diga explicitamente e corrija mesmo assim no branch da PR.
5. Para um advisory de dependência transitiva, adicione no `package.json` um `overrides` da dependência vulnerável para uma versão corrigida do mesmo major, depois regenere o lockfile com `npm install`. Não aceite o downgrade breaking proposto pelo npm; se o override não for compatível, explique o que quebra em vez de aplicá-lo.
6. Se o branch estiver em conflito (`mergeable_state` DIRTY), faça `git merge origin/main`: nunca rebase nem force push. Resolva os conflitos privilegiando as versões da main e regenere o lockfile com `npm install`.
7. Verifique localmente no branch antes do push: `npm ci`, `npm audit --audit-level=high`, lint, build, test.
8. Confira se a mensagem do commit descreve de verdade o diff; se não, alinhe-a.
9. Faça push em fast-forward no head branch (`git push origin HEAD:<head-branch>`), sem force, e deixe o CI rodar.

## Resultado esperado

- Um único push fast-forward no head branch da PR, nenhum force push, nenhum branch paralelo.
- Fix mínimo e sustentável: override corrigido em vez de downgrade breaking.
- Resposta final concisa em português: causa, fix aplicado, verificações locais, commit e branch, estado do CI, o que falta para quem deve mergear.
- Nenhum deploy sem ok explícito.

## Como verificar

- `gh pr view <n> --json headRefName,mergeable,statusCheckRollup` mostra o head certo, a PR mergeable e checks verdes.
- `npm audit --audit-level=high` sai limpo; `npm ci`, lint, build e test verdes localmente.
