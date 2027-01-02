---
name: Proposições de canais copiar-colar
description: Apresenta instruções ou modificações para canais como blocos de texto prontos para copiar e colar no chat, um por canal, sem passos intermediários nem solicitação de confirmação. Para usar sempre que propor títulos, instruções ou membros de canais ao usuário.
---

## Procedimento

1. **Prepare todas as propostas em um único giro.** Antes de responder, complete a elaboração completa (texto, títulos, membros): as propostas devem ser definitivas, não rascunhos.
2. **Formato: um bloco de texto por canal.** Para cada canal, um bloco de código `text` enquadrado por seções `##` com o nome do canal (e id/short id se conhecido), pronto para copiar e colar no chat. Uma única mensagem com todos os canais.
3. **Estrutura interna de cada instrução** (substituição completa): `Propósito:`, depois seções `Estado`/`Pipeline` (se necessário), `Roles` (um por linha, «Nome: tarefa»), `Vínculos` (gastos 0€ sem ok explícito, deploy/merge apenas com ok e CI verde, secretos), `Output` (deliverable, estado, próxima ação).
4. **Títulos:** se mudar o título, proponha-o no bloco ou ao lado da seção do canal, como texto pronto, não como explicação.
5. **Nenhum passo intermediário:** não pergunte «procedo?» nem apresente opções A/B/C para o formato; entregar os blocos já é a ação.
6. **Nenhuma confirmação nem agradecimento:** após o usuário colar, aplique as modificações e apresente apenas o resultado (o que foi aplicado, verificado).
7. **Evite referências meta:** dentro dos blocos, nada sobre como foram escritas as instruções ou referências a conversas anteriores; os blocos devem ser autônomos e legíveis por qualquer pessoa que os copie no canal.

## Armadilhas comuns

- Nunca agrupe mais de um canal em um único bloco: se estão unidos, o colar acabará no canal errado.
- Nunca marque os blocos como «proposta» ou «para confirmar»: o usuário cola diretamente; um texto ambíguo cria um giro adicional.
- Não publique os blocos se faltar mesmo um canal solicitado: o giro deve cobrir todas as modificações em uma única vez, caso contrário são necessários giros de completamento.
- Se um limite de plataforma bloquear a aplicação (ex. fila ou limite de mensagens), signalize em uma linha após os blocos, sem interromper a entrega.

## Resultado esperado

Uma única mensagem com: seção `##` para cada canal, um bloco `text` copiável para cada um, todas as modificações (instruções, títulos, membros) cobertas. Verificação final: cada bloco é autônomo, substituição completa, sem secretos ou dados pessoais, e a contagem de canais corresponde ao solicitado.