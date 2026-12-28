---
name: validare-pronuncia-con-suno
description: Executa um A/B real no Suno para perceber se uma grafia orientada muda
  mesmo a pronúncia cantada, e depois atualiza os conteúdos distinguindo o que está
  testado do que continua hipótese. Usa-a quando tiveres de validar acentos, duplas,
  hiato ou outras correções fonéticas antes de as publicar, ou quando chegarem novos
  resultados de teste.
---

# Validar pronúncia com Suno

## Procedimento

1. **Pede o ok de créditos e conta.** Usa a conta e os créditos do Suno só com autorização explícita. Não publiques nem gastes mais nada sem ok.
2. **Escolhe apenas uma estrofe de teste**, idêntica para A e B, que contenha as palavras-alvo. Muda uma só variável de cada vez, senão a diferença não é atribuível.
3. **Define A e B:** A é a grafia normal, B a grafia orientada a verificar (acento, hífen, divisão em sílabas). Anota exatamente as variantes.
4. **Conta os créditos antes de gerar.** Uma geração custa N créditos e cada take soma: calcula quantas pares A/B consegues realmente fazer. Com poucos créditos o teste continua uma indicação, não uma prova.
5. **Gera com o conector Suno MCP** (criação de áudio, espera, análise, vozes). Mantém estilo, voz e parâmetros idênticos para A e B.
6. **Compara dentro da mesma faixa, com 2 takes por variante.** Não compares faixas diferentes. Pergunta só isto: a palavra-alvo mudou? Se sim, o caso está testado com resultado; se não, a correção deve ser rebaixada.
7. **Regista o estado de cada caso:** testado-confirmado, `[testato: nessun effetto]`, incompleto, não testado. Não contes entre as correções ativas um caso refutado ou sem resultado A/B. Um filtro de copyright ou um erro não são um resultado: são um teste incompleto.
8. **Atualiza os ficheiros indicados** (versões cliente IT e EN, ou só as pedidas): retira as correções refutadas, marca `[ipotesi]` e `[non testato]`, atualiza contagem, secção de resultados, checklist e créditos restantes.
9. **Não toques no master interno** se o pedido diz só das versões cliente, e **não publiques** sem ok.
10. **Responde com o que mudaste** e a nova contagem das correções ativas.

### Regras para evitar os erros típicos

- Acento (p. ex. palavra Esdrújula ou llana): pode não mudar a saída, porque o modelo frequentemente ignora o sinal gráfico. Não o presents como solução sem um A/B.
- Hífen: não cria pausa nas duplas nem no hiato. Não o proponhas como fix automático.
- Duplas: muitas já saem geminadas com a grafia normal. Verifica o caso base antes de inventar uma grafia orientada.
- Hiato: duas vogais juntas podem já estar separadas. Testa uma geração com vários takes, não uma única escuta.
- GL, GN, SC e ênfase: no teste alargado, a grafia orientada (fami-lia, fami-lya, si-nyo-ra, shenza, amooore) não mudou a pronúncia de forma fiável. Não as juntes às correções ativas sem um novo A/B.
- Filtro de copyright: pode bloquear uma variante. Sinala o caso como incompleto e não deduzas nada sobre a pronúncia.

## Como o utilizador quer o resultado

- Italiano claro, tom direto com o « tu »; nas versões cliente sem nomes internos, contas ou secções de trabalho.
- Cada correção tem um estado explícito: testada (com resultado), hipótese, ou não testada/incompleta.
- Sem números inventados: declara sempre os créditos restantes e o que falta.
- Contagens coerentes entre título, subtítulo, secção de resultados e checklist (casos totais distintos das correções ativas).
- Se atualizares italiano e inglês, mantém-nos alinhados e com o marcador de língua correto.
- Com poucos créditos escreve claramente « indicação, não prova ».

## Como verificar

- Cada caso A/B reporta: variante A, variante B, número de takes, resultado.
- Os casos refutados estão marcados `[testato: nessun effetto]` e nenhuma correção refutada continua listada como ativa.
- Correções ativas = casos totais − casos refutados − casos não testados ou incompletos.
- Os créditos restantes estão anotados e coerentes com a possibilidade de fazer mais testes ou não.
- As versões cliente não contêm nomes internos; os passos noutra língua têm o marcador `lang` certo.
- O master interno não mudou se não foi pedido e nada foi publicado sem ok.