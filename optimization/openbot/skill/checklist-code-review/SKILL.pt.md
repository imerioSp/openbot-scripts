---
name: checklist-code-review
description: "Checklist para code review de PR/diff (correção, segurança, testes,
  legibilidade) com relatório padrão sem linhas ambíguas e abertura de issues
  sobre os achados. Usa-a quando devers revisar código ou uma pull request e quando
  devers aprovar ou mergear, distinguindo um check instável de um erro real."
---

# Checklist code review

## Objetivo
Encontrar bugs reais e riscos, com fix mínimo e concreto.

## Procedimento
1. **Contexto**: o que muda, área em risco, arquivos tocados.
2. **Correção**: casos limite, erros, null/vazios, concorrência, regressões.
3. **Segurança**: inputs não confiáveis, authz, secret, injection, dependências.
4. **Testes**: cobertura do caso novo/bug, testes frágeis.
5. **Simplicidade**: código morto, complexidade inútil, nomes claros.
6. **SHA do fix**: antes de declarar uma PR pronta ou mergeável, compara o SHA do commit do fix com o head da PR: um fix pushado para uma branch nova não atualiza a PR, então tem de ser levado para a branch certa sem force push e tem de se esperar a nova CI nesse SHA.
7. **Checks obrigatórios**: antes de atribuir a outro agente o fix de um check obrigatório vermelho, verifica se é instável: relança o job falhado e, se passar e `mergeable_state` for `clean`, aprova e mergeia. Um timeout de um teste E2E não é em si um erro da PR, porque pode depender do ambiente; se o rerun continuar vermelho, não mergeies e atribui o fix ao agente responsável indicando PR, check, teste e linha. Se `Audit (high)` falhar por um pacote transitivo, verifica se a vulnerabilidade já está presente na main: se estiver, não peças um downgrade breaking, mas um override npm no próximo patch da mesma major.
8. **Achados**: se a review encontra anomalias, melhorias ou otimizações, abre sempre uma issue e avisa o Orchestratore com o link, sem ficar pelo relatório; se o Linear recusar por limite de issues, abre no Jira (`ispbot.atlassian.net`, projeto `MYP`) em vez de adiar a abertura.

## Output
- Lista de findings: `severità | file:linea | problema | fix minimo`.
- Depois: o que está ok / o que falta para aprovar.

## Relatório padrão para uma PR
Uma linha por PR, sem placeholder:
`PR #<numero> | <titolo> | stato: <aperta/mergiata> | check: <verdi/rossi/pendenti> | mergeable: <sì/no/conflitto> | SHA rivisto: <sha> | azione: <approvata/mergiata/in attesa/bloccata> | motivo o blocco`

Regras:
- Não escrevas "(corretto sotto)" sem uma correção explícita na mesma linha.
- Se mergeares, reporta o SHA do merge e o check seguinte.
- Se não mergeares, indica numa linha quem deve fazer o quê.
- Não declares um check verde sem o ter lido.

## Verificação
- Cada finding aponta para linha/arquivo real.
- Nenhum falso alarme vendido como certeza.
- Cada linha do relatório tem número de PR, SHA e ação coerentes.