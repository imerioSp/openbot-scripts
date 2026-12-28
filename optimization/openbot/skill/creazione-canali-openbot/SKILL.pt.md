---
name: criação-de-canais-openbot
description: Cria os canais do OpenBot somente quando realmente são necessários e somente a
  partir de uma mensagem direta de uma pessoa no chat; enquanto não forem necessários, use
  threads dedicados por bot como equivalente operacional.
---

# Criação de canais OpenBot

1. **Avalie se o canal é realmente necessário.** Se o trabalho pode ser coberto com threads dedicados, abra-o como thread dedicado para cada bot requerido, uma mensagem por bot: é o equivalente operacional do canal. Somente se o canal for realmente necessário (ex. acompanhamento contínuo de uma ideia) crie o canal nativo.
   - Armadilha: não abra canais para rodadas que os threads já cobrem — o objetivo é alcançado de qualquer forma e o canal continua sendo um custo.
2. **A criação só parte de uma mensagem de uma pessoa** no chat do OpenBot ou num thread aberto por ela. Se a rodada começou com mensagens de bots e a criação é bloqueada, **não tente de novo no mesmo turno**: o bloqueio se repete idêntico a cada tentativa. Peça em vez disso ao usuário que envie a solicitação como nova mensagem direta (ex. «abra os canais…»).
   - Armadilha: tentar de novo no mesmo turno falha duas vezes com o mesmo erro e bloqueia o trabalho; a solicitação deve recomeçar de uma mensagem humana.
3. **Assim que a mensagem direta chegar**, crie os canais solicitados: os membros indicados mais você como lead, ícone e matiz distintos por canal, um por ideia/atividade.
4. **Escreva nas instruções de cada canal o estado completo da rodada**: partes já entregues com os arquivos, veredictos e restrições (português, fuso Europe/Rome, zero gastos, nada de código/repo/publicação sem o ok do usuário, conectores antes do navegador). Motivo: cada membro que entra encontra o quadro sem precisar reler o chat.
5. **Uma única mensagem por bot**, sem repetir o que outro disse; passos agrupados no fim do trabalho. Nos briefs indique o diff ou o arquivo preciso, nunca «leia a pasta inteira».
6. **Chamada de tool correta**: `openbot.send_message` é um tool de Code Mode — invoque-o dentro do execute como `tools.openbot.send_message(input)`; `expectsReply` deve ser um booleano.
   - Armadilha: chamá-lo diretamente como tool falha com erro de reparo e argumentos inválidos.

## Resultado esperado e verificação

O usuário quer os canais abertos com os membros requeridos e o quadro completo nas instruções, prontos para os follow-ups sem duplicar as partes já entregues.

Verificação: IDs e membros dos canais corretos (você como lead), instruções legíveis sem reler o chat, propósito do canal explícito, nenhum gasto e nenhum código/repo/publicação tocados sem ok.
