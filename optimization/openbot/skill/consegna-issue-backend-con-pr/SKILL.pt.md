---
name: entrega-de-issue-backend-com-pr
description: "Gerencia a entrega end-to-end de uma issue de backend: implementa os
  fixes mínimos, adiciona testes dedicados, executa a suite completa e o bandit nos
  arquivos tocados, abre a PR sem fechar a issue, comenta o resultado e pede ao PR
  Approver para avaliar e dar merge."
---

# Entrega de issue de backend com PR

## Procedimento
1. Parta do repo e da issue: leia o brief e o código envolvido, identifique o comportamento esperado e os casos limite. Se o brief for ambíguo, peça apenas o mínimo indispensável.
2. Implemente o fix mínimo e direcionado, coerente com o estilo do repo. Não amplie o perímetro.
3. Adicione testes dedicados para cada caso da issue: happy path, erros, idempotência, ausência de jobs órfãos ou de envios duplos quando relevante. Os testes devem falhar sem o fix.
4. Se os testes exigirem um banco de dados real, use o PostgreSQL local: inicie o cluster, crie um banco dedicado, use apenas dados fictícios e depois pare o cluster ao fim do trabalho.
5. Execute a suite completa, não apenas os testes novos, e corrija as regressões. Execute `bandit` apenas nos arquivos tocados e trate os achados introduzidos ou residuais relevantes.
6. Verifique o diff: nenhum arquivo gerado, nenhum secret, nenhuma mudança não relacionada.
7. Abra a PR para a branch principal com título e corpo que liguem a issue, resumam o fix e listem os testes executados. Não feche a issue.
8. Publique na issue um comentário com o resultado: o que mudou, testes e bandit, link para a PR e status da PR. Não cole secrets.
9. Peça ao PR Approver para avaliar e dar merge na PR; não espere um ok explícito do usuário. Passe as referências da PR e o contexto necessário.
10. Quando o PR Approver responder, reporte o resultado: aprovada e com merge, ou motivos de bloqueio e checks falhados. Se forem necessárias correções, atualize a PR e repita os testes e o bandit nos arquivos tocados.

## Regras e armadilhas
- Passo 2: não corrija mais do que o necessário, porque você amplia o risco e a review.
- Passo 3: não se limite aos testes da issue se tocar caminhos compartilhados, porque a suite completa pode revelar regressões.
- Passo 4: não reutilize os bancos de outros agentes, porque os dados se misturam; não deixe o cluster ligado.
- Passo 5: não declare o bandit limpo sem executá-lo nos arquivos tocados, porque os achados ficam ocultos.
- Passo 7: não feche a issue com a PR, porque o fechamento segue o fluxo acordado.
- Passo 9: não espere aprovação humana se o processo envolve o PR Approver, porque você bloqueia a entrega.

## Como deve ser o resultado
- PR pequena e focada, com testes e descrição verificável.
- Issue atualizada com comentário conciso e link para a PR.
- Nenhum merge feito por você: o merge é feito pelo PR Approver.
- Relatório final conciso: issue, PR, mudanças, testes, bandit, resultado da aprovação e do merge.

## Verificação
- Os testes novos cobrem os casos da issue e a suite completa está verde.
- `bandit` nos arquivos tocados não mostra achados residuais relevantes.
- A PR está aberta, ligada à issue, com os checks de CI iniciados ou verdes, e a issue não fechada.
- O comentário na issue contém o resultado e o link para a PR.
- O PR Approver deu resultado; se bloqueada, os motivos e os próximos passos são reportados.
