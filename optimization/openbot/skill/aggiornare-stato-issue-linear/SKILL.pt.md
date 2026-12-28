---
name: Atualizar status de issues no Linear
description: Atualize o status das issues no Linear usando primeiro o conector
  Composio, que aplica corretamente as mudanças de status; se ele não estiver
  disponível ou não conseguir, delegue a operação ao Orchestratore. Use-a quando
  você precisar mover issues de status no Linear (Done, In Progress ou outro).
---

# Atualizar status de issues no Linear

## Procedimento
1. Determine com precisão a issue e o status de destino (ex. Done, In Progress, Backlog) e reúna a evidência que justifica a mudança.
2. Tente **primeiro** o conector **Composio** para atualizar o status da issue. Use a ferramenta de atualização de issues disponibilizada pelo conector e defina o status desejado.
3. Após a chamada, **releia a issue** e verifique se o status aplicado corresponde ao solicitado.
4. Se o conector não estiver disponível, não expuser o status solicitado ou a modificação não for aplicada, **não insistir com a API direta do Linear** e passe para o ponto 5.
5. Peça ao **Orchestratore** para atualizar o status da issue, indicando a issue, o status atual, o status de destino e o motivo; forneça a evidência reunida.
6. Feche reportando explicitamente quais issues foram atualizadas, quais ficam para atualizar e a quem a operação foi delegada.

## Regras e armadilhas
- Não use a API direta do Linear para mudar o status: a operação de atualização não aplica `status`, `statusType` nem `completedAt`, então a issue permanece no status anterior mesmo que a chamada pareça ter funcionado.
- Verifique sempre o status releio a issue após cada modificação: uma resposta positiva não garante que o campo tenha sido aplicado.
- Não contorne a ausência do conector com tentativas repetidas na API direta: passe imediatamente ao Orchestratore para evitar deixar a issue em um status incorreto.
- Quando delegar, torne a solicitação autossuficiente: issue, status de destino, motivo e evidência, assim o Orchestratore pode agir sem verificações adicionais.

## Resultado esperado e verificação
O resultado só é válido se o status da issue no Linear estiver **efetivamente mudado** e verificado com uma releitura. Caso contrário, a solicitação ao Orchestratore deve ser enviada e a situação deve ser reportada com clareza ao usuário: o que foi atualizado, o que fica em aberto e quem cuida disso.
