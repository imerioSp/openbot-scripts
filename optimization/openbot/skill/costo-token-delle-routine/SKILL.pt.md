---
name: custo-de-tokens-das-rotinas
description: "Decide onde fazer as rotinas de um agente rodarem para reduzir o custo em
  tokens: [redacted] chat principal, thread e agente dedicado, considerando permissões de
  envio e limpeza do thread. Use-a quando uma rotina roda num chat já longo ou quando alguém
  pergunta se vale a pena criar um agente dedicado."
---

# Custo de tokens das rotinas

## Procedimento
1. Reúna os fatos antes de aconselhar: para cada rotina anote cadência, o que ela deve fazer (enviar mensagens a outros agentes, ler perfis, ler transcripts) e onde roda (chat principal, thread, agente dedicado).
2. Estime o custo por run como o tamanho do contexto de partida: uma rotina no chat principal parte do chat inteiro, então custa mais conforme o chat cresce, mesmo que a rotina faça pouco. Uma rotina semanal num chat longo pode custar mais que uma diária num thread curto.
3. Antes de propor um agente novo, avalie `runIn: "thread"`: move a rotina para o próprio thread. Regra: prefira o thread quando as rotinas apenas precisam rodar e enviar mensagens, porque um agente novo exige perfil, modelo, MCP e permissões para configurar e manter.
4. Verifique as permissões: se a rotina deve enviar mensagens a outros agentes, o thread precisa ter permissões de envio; sem elas, a rotina roda mas não entrega nada. Confira antes de dizer que o thread basta.
5. Planeje a limpeza: um thread reutilizado cresce a cada run e volta a custar como o chat principal. Regra: preveja rotação ou limpeza periódica do thread, senão a economia some.
6. Reduza primeiro a frequência e o trabalho da rotina (cadência, instruções), depois mova: menos runs e contextos mais curtos somam. Não proponha um agente dedicado apenas pela frequência.
7. Se faltar o dado que decide (quão longo o chat realmente é, quantos tokens por run), peça esse dado em vez de adivinhar.

## Resultado
- Uma recomendação única e clara (thread, agente dedicado, ou deixar onde está) com o motivo em 3-5 linhas.
- As ressalvas que mudam a escolha: permissões de envio, limpeza do thread, cota do modelo.
- O dado faltante, se a escolha depende de um valor desconhecido.
- Escreva em português, conciso, sem repetir o contexto que o usuário já deu.

## Verificação
- Após a mudança, compare o contexto de partida por run antes e depois (tamanho do thread contra chat principal).
- Confira que as rotinas continuem com permissões de envio e que o thread não cresça sem limpeza.
