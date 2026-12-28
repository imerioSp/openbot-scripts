---
name: Verificação de regressão PR
description: "Verifica localmente uma PR antes do merge: checkout do SHA, instalação de
  dependências, lint/test/build do projeto, controlo da cobertura da feature tocada e
  relatório Status/Result/Evidence. Usa-a quando te pedirem para verificar uma PR ou uma
  regressão num branch."
example-prompt: Verifica a regressão da PR #123 no novo SHA e diz-me se está verde.
---

# Verificação de regressão PR

## Procedimento

1. **Reúne os dados da PR.** Anota repo, número da PR, branch, SHA head, ficheiros tocados e objetivo. Se faltar o SHA, lê-o da PR (GitHub/API) e trabalha nesse, não num commit mais velho.
2. **Prepara um checkout limpo.** Clona ou atualiza o repo em `/tmp/opencode/<repo>` (ou pasta temporária dedicada). Faz checkout do branch/SHA da PR. Não trabalhes em cópias sujas usadas para outra coisa.
3. **Instala e obtém os comandos.** Lê `package.json`, `Makefile`, a CI ou o README para os comandos reais de lint, test e build. Usa os comandos do projeto (p. ex. `npm ci`, `npm run lint`, `npx vitest run`, `npm run build`), não comandos inventados.
4. **Verifica a cobertura da feature.** Compara os ficheiros tocados pela PR com os testes existentes. Se a feature/fix não estiver coberta, adiciona ou atualiza só testes (nada de lógica de produção). Se a cobertura for adequada, executa os testes existentes.
5. **Executa as verificações.** Lança lint, test e build (e typecheck se previsto). Reporta a contagem exata (p. ex. 227/227, 34 ficheiros) e o resultado de lint/build. Se um comando falhar, reporta comando, erro essencial, e se a falha é do código ou do ambiente.
6. **Controlos específicos do fix.** Verifica explicitamente o caso assinalado (p. ex. evento duplo, revogação de consentimento, estado 401, caso limite do bug). Um verde genérico não basta se o caso da PR não foi exercitado.
7. **Limpeza e limites.** Sem merge, deploy, nem alterações de produção. Podes fazer push só de ficheiros de teste novos ou modificados, e só depois de verificar que o diff contém apenas testes. Se não for preciso push, deixa o checkout em /tmp.

## Resultado

Responde com:
- **Status:** verde/vermelho/bloqueado.
- **Result:** o que foi verificado (lint/test/build, cobertura do caso da PR).
- **Evidence:** repo/PR/SHA, comandos, contagens, ficheiros de teste tocados.

Sem logs ruidosos, sem merge/deploy, sem abrir issue salvo pedido explícito.

## Verificação

- O SHA verificado coincide com o head da PR.
- Os comandos reportados são os realmente executados.
- A contagem de testes é explícita e o caso do bug está coberto ou motivadamente não coberto.
- Nenhum ficheiro de produção modificado/enviado por push.
