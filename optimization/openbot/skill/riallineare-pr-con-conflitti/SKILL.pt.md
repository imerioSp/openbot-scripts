---
name: Riallineare PR con conflitti
description: "Realinha uma pull request em conflito com main: merge de main para a branch, resolução de código, documentação e lockfile, regeneração da baseline PDF e reverificação completa antes de repushear. Usa-a quando uma PR tem mergeable_state dirty, os checks não arrancam por conflitos ou a branch ficou atrás."
---

# Alinhar PR com conflitos

## Objetivo

Levar uma PR em conflito a um estado mergeável: branch alinhada a `main`, conflitos resolvidos sem perder trabalho, checks verdes no head atualizado.

## Workflow

1. **Estado real antes de tocar em nada**
   - Lê a PR (número, head, base, `mergeable_state`) e os checks exigidos.
   - `git fetch origin` e verifica quantos commits ela está atrás: `git log --oneline HEAD..origin/main`.
   - Se a branch já está atrás de main mas sem conflitos, faz primeiro o update branch via UI/API e salta para a verificação.

2. **Prepara um clone limpo**
   - Trabalha num clone do repo, não nas pastas do workspace.
   - `git checkout <branch>` e `git merge origin/main` (não rebase em branches partilhadas já abertas em PR, salvo pedido explícito: o rebase exige force push).

3. **Resolve um conflito de cada vez**
   - Código: entende a intenção de ambas as partes (`git log`/blame nos blocos) e mantém a semântica, não só a sintaxe. Se o main renomeou algo, converge para o nome do main e atualiza os call site.
   - Documentação e texto: mantém ambas as adições se não se contradizem.
   - Lockfile e gerados: não os resolvas à mão. Regenera com o package manager do repo e verifica que o diff toque só o lockfile.
   - Se um ficheiro é binário ou gerado (baseline PDF, snapshot): regenera-o com o script do repo, não faças merge do binário.

4. **Reverificação completa**
   - Lint, typecheck, unit, build locais.
   - Testes de integração/E2E que o repo exige.
   - Regenera a baseline PDF/snapshot se existir um script dedicado e verifica o diff: deve conter apenas as alterações esperadas.
   - Repete os checks que a CI obrigatória executa, para que a PR não volte a ficar vermelha.

5. **Push e espera**
   - Push normal (`git push`), sem force push se não autorizado.
   - Espera pelos novos checks no head atualizado: os checks obrigatórios valem sobre o merge commit atualizado, não sobre o antigo.
   - Atualiza a PR/o responsável com: PR, conflitos resolvidos, ficheiros tocados, resultado dos checks.

## Regras

- Nunca force push, nunca merge ou fecho da PR sem ok explícito do titular.
- Se o conflito é sobre lógica que não conheces, para, reporta os ficheiros e pergunta ao responsável do código: melhor um bloqueio claro do que uma resolução inventada.
- Reporta: número da PR, resultado, sha, motivo do bloqueio se ela continuar bloqueada.

## Verificação de sucesso

A PR está `mergeable`, os checks obrigatórios estão verdes no último head e o diff face ao main contém apenas o trabalho pretendido.
