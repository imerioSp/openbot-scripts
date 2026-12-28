---
name: Fluxo de PR com revisão multi-agente
description: "Gerencia uma PR da abertura ao merge com revisão multi-agente:
  abre a PR, avisa o Orchestratore que ativa o CodeReviewBot, o Test Engineer e o
  Security Reviewer, e só com checks verdes aciona o DevOpsBot para o merge.
  Use-a para toda PR."
---

# Fluxo de PR com revisão multi-agente

## Procedimento

1. **Comece pelo ticket.** Quando você recebe uma issue ou um bug, siga com o fix sem pedir confirmação; peça apenas se faltarem informações essenciais. Se vários tickets descrevem o mesmo problema, verifique se são duplicados e cubra-os com um único patch citando-os todos.

2. **Aplique a correção mínima em um branch dedicado.** Feche o ticket sem tocar código não relacionado: um diff amplo atrasa a revisão e o merge.

3. **Verifique localmente antes de abrir a PR.** Execute lint, test suite do projeto e build; adicione testes do comportamento correto quando o fix exigir. Não abra a PR com checks locais vermelhos: a pipeline multi-agente partiria dos mesmos erros.

4. **Abra a PR.** Descreva: tickets cobertos com link, arquivos modificados, sintoma e causa, fix, comandos e verificações executadas, o que fica fora do scope. Não faça merge, deploy nem gastos nesta etapa.

5. **Avise o Orchestratore logo após a abertura.** Não se limite a esperar a revisão do usuário: o Orchestratore ativa o CodeReviewBot (revisão do código), o Test Engineer (test suite do projeto) e o Security Reviewer (revisão de segurança). Sem este aviso a PR fica parada.

6. **Gerencie os resultados dos checks.** Para cada apontamento: corrija na mesma PR se estiver dentro do perímetro; se estiver fora do scope ou não for bloqueante, rastreie-o em um ticket separado e declare-o na PR. Atualize a PR com as referências aos tickets, citando os já existentes em vez de abrir novos para duplicados.

7. **Feche o fluxo só com todos os checks verdes.** Quando a revisão do código, a test suite e a segurança estão ok, o Orchestratore aciona o DevOpsBot para o merge. O merge só acontece depois do ok explícito do usuário: não faça merge você mesmo, nem com a PR verde.

8. **Reporte o resultado.** Liste a PR com o link, os arquivos modificados, as verificações executadas, os checks concluídos e o que permanece aberto.

## Armadilhas

- Depois da PR avise o Orchestratore, não só o usuário: sem aviso não arrancam revisão, testes e segurança (etapa 5).
- Não faça merge nem deploy com checks verdes: o merge passa pelo DevOpsBot e o deploy exige ok explícito (etapas 4 e 7).
- Uma security review sem vulnerabilidade não fecha os apontamentos que não são de segurança: triagem em tickets e decida se estão no scope (etapa 6).
- Não abra novas issues para problemas já rastreados: refira-se aos tickets existentes, mesmo quando são duplicados (etapas 1 e 6).
- Notas não bloqueantes (ex. CSS) ficam fora da PR: declare-as e rastreie-as, não amplie o diff (etapas 2 e 6).

## Como o resultado deve ser

- Síntese breve em português, na abertura, com a ação pedida ao usuário (normalmente revisão e merge).
- Link para a PR e para os tickets, lista dos arquivos modificados, resultado numérico de lint, testes e build.
- Nenhum deploy ou gasto declarado se não for pedido; tom direto.

## Como checar

- PR aberta e atualizada com todas as referências aos tickets.
- Orchestratore avisado e os três checks (código, testes, segurança) executados.
- Lint sem erros, testes verdes, build ok.
- Merge só depois do ok do usuário; tickets atualizados ou fechados.
