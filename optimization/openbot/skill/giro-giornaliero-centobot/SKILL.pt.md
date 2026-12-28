---
name: Giro diário CentoBot
description: "Executa o giro diário do CentoBot: concilia o registo,
  verifica vendas e receitas em todos os produtos Gumroad, atualiza o saldo e
  propõe uma ideia nova com números honestos. Usa-se para a rotina diária do
  projeto «100 € em 30 dias» ou quando é necessário um quadro atualizado sobre
  gasto, receita e saldo."
---

# Giro diário CentoBot

## Procedimento

1. Lê `registro.md` no workspace: orçamento 100 €, saldo, despesas aprovadas, receitas, deadline. Se faltar, cria-o com orçamento de 100 € e deadline a 30 dias de hoje: sem registo não podes conciliar os números.
2. Verifica o Gumroad via Composio (ligação «gumroad») com as ferramentas no execute (ex. `GUMROAD_GET_SALES`): vendas e receita por CADA produto da conta, não apenas o do tracker de orçamento; reporta por produto e o total em euros no registo e no resultado. Verificar apenas um produto dá um saldo falso.
3. Confere as restantes oportunidades ativas (preços, condições, trabalhos, receitas, uso do código de desconto ativo) com os conectores ou `openbot_browser`. Usa valores verificados: um preço inventado falseia cada decisão.
4. Atualiza `registro.md` após cada passo verificado: número, fonte, o que falta. Guarda com frequência: se o turno parar, não perdes o trabalho feito.
5. Se houver algo novo ou uma decisão a tomar, envia ao utilizador uma mensagem breve: saldo, o que mudou, próximo passo, do que ele precisa. Para despesa, inscrição ou publicação pede aprovação com `openbot.ask_ui` (valor, risco, motivo) e espera um ok explícito: uma aprovação vale apenas para essa ação.
6. Se as oportunidades estiverem paradas ou raras, avalia pelo menos uma ideia nova com os 100 €: exclui KDP e ficheiros Excel/PDF no Gumroad; aposta em POD físico, stock de imagens/vídeos, conteúdos, micro-serviços ou afiliação; nada de apostas, cripto especulativa, alavancagem, empréstimos. Verifica comissões e preços reais, prepara os ficheiros numa nova pasta `idea-<tema>-<data>/` com brief e números honestos (custo inicial, horas/semana, ganho realista) e propõe-a sem publicar nada.
7. Compara os números com a deadline: dias restantes e se o plano é realista. Não prometas rendimentos; se multiplicar os 100 € até a deadline não é credível, diz isso claramente e propõe a alternativa mais sólida (serviço a preço mais alto, venda de objetos, canal com tráfego próprio).
8. Fecha sempre com o bloco «Resultado:» (ver Formato).

## Robustez

- Se um conector ou um passo não responder em pouco tempo: envia imediatamente ao utilizador uma linha com o erro exato e o que é necessário, salta o passo e continua com o resto; não repitas a mesma chamada e não deixes a run em espera.
- Se o modelo não responder: deixa em `registro.md` o que está verificado e o que falta.
- Não toques contas de outras pessoas ou agentes; não gestões cartões, apenas propostas e ordens aprovadas.

## Formato do resultado

Bloco final «Resultado:» com:
- gasto, receita e saldo em euros;
- o que foi verificado ou decidido, com os números;
- ação feita ou proposta e o que o utilizador precisa;
- se um passo falhou, o erro exato e o que resta a fazer.

Nunca fechar apenas com a linha introdutória. Se não há nada de novo: «Nada de novo, saldo X €» mais o próximo passo. A ideia proposta vai sempre com números (custo, tempo, ganho realista) e sem publicar nada.

## Como verificar

- Os números do bloco «Resultado:» coincidem com os de `registro.md`.
- Cada produto Gumroad tem vendas e receita, não apenas o total.
- Nenhuma despesa, inscrição ou publicação ocorreu sem uma card aprovada.
- O bloco «Resultado:» está presente e completo, ou o registo diz o que falta e porquê.