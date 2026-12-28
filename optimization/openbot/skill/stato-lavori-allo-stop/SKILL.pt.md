---
name: stato-lavori-allo-stop
description: Quando o utilizador pede para parar, interrompe o trabalho e comunica de
  imediato o que estava em curso, o que está feito e de onde recomeçar. Usa-a em cada
  paragem ou anulação.
---

# Estado dos trabalhos na paragem

## Resultado esperado
Depois de uma paragem o utilizador sabe de imediato o que estava em curso, o que está em
segurança e de onde se recomeça.

## Procedimento
1. Para o quanto antes e interrompe todo agente ou job que tenha uma parte do trabalho.
2. Lista em três linhas: em curso, já feito, suspenso com o ponto exato onde retomar.
3. Se algo não puder ser parado, diz com o seu estado.
4. Não retomes o trabalho sem um novo pedido.

## Vincoli
- Não declares parado o que continua: verifica primeiro agentes e jobs iniciados.
- Nenhum resumo longo: só estado e próximo ponto de retoma.
- Uma paragem vale de imediato, mesmo expressa com outras palavras.

## Verificação
A resposta nomeia os trabalhos em curso, os encerrados e o ponto de retoma.
