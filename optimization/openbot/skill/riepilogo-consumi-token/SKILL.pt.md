---
name: riepilogo-consumi-token
description: Prepara o resumo diário dos consumos de tokens e dos custos estimados por bot e por modelo, com comparação ao dia anterior, e publica-o no chat e no Telegram. Usa-o quando for pedido o resumo de consumos do dia (00:00-24:00 Europe/Rome).
---

# Resumo de consumos de tokens

## Procedimento
1. **Pede os dados ao OptimizerBot com uma única mensagem.** Pede os consumos do dia 00:00-24:00 Europe/Rome usando o tool de envio de mensagens com `expectsReply: true`, e pergunta num só golpe: tokens por bot e por modelo, custos estimados do dia, totais de ontem para a comparação. Uma só mensagem, porque cada cadeia entre bots consome tokens e torna o resumo menos legível.
2. **Espera a resposta.** Não envies lembretes nem mensagens de confirmação ou agradecimento: os dados voltam como resposta do bot.
3. **Decide se há dados.** Se a resposta estiver vazia ou não contiver consumos, publica no chat uma única linha que o diz e para por aqui, sem enviar nada no Telegram.
4. **Publica o resumo no chat, em italiano.** Inclui: tokens por bot e por modelo, total de tokens (input/output), custo estimado em USD e EUR, comparação com o dia anterior (variação percentual). Põe os bots em tabela e os totais em linhas destacadas.
5. **Explicita os custos.** Indica quais bots/modelos são pagos e com que custo; precisa que os modelos gratuitos valem $0, senão o total parece não bater.
6. **Envia o mesmo texto no Telegram.** Usa o tool Composio `TELEGRAM_SEND_MESSAGE` (não o browser) com o chat_id guardado em memória com etiqueta dedicada ao destinatário. Se essa memória não existir, salta o passo sem erro e deixa apenas a mensagem no chat.
7. **Sinaliza as anomalias.** Se uma rotina programada não arrancou à hora prevista, diz no resumo e sugere verificar se o OpenBot continua em execução na faixa nocturna ou mover a hora.

## Como deve aparecer o resultado
- Título com a data do resumo.
- Tabela `Bot | Modello | Token` ordenada por tokens decrescentes.
- Linha de total com tokens, custo USD e EUR.
- Linha de comparação com o dia antes: tokens e variação percentual.
- Nota breve sobre onde estão os custos e sobre eventuais anomalias.

## Verificação
- A soma dos tokens por bot coincide com o total declarado.
- O custo em EUR usa o câmbio do dia e mantém-se coerente com o em USD.
- A variação percentual corresponde aos totais de hoje e de ontem.
- Se o Telegram não foi enviado (memória ausente ou erro), declara-o explicitamente no chat.
