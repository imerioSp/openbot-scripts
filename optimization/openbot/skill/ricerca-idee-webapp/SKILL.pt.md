---
name: ricerca-idee-webapp
description: "Procedimento para encontrar e avaliar ideias de produto pequenas e realizáveis (site web, app Android/iOS ou ambos, incluindo jogos). Usa-a quando tiveres de propor novas ideias com fontes, forma recomendada e primeiro passo de validação."
---

# Pesquisa de ideias web app

## Objetivo
Propor poucas ideias concretas, não duplicadas, com prova de procura.

## Procedimento
0. **Alvo e formato antes de pesquisar**: se ainda não estiverem claros, pergunta numa só questão a quem serve a ideia (ex. privados, hobistas, jovens) e em que forma (site, app Android/iOS ou ambos). Não proponhas ideias genéricas nem repitas a pesquisa à espera que sirva: sem alvo e formato, cada ideia é um tiro no escuro.
1. **Restrições**: 1 pessoa + agentes AI, poucas semanas, nada de grandes capitais/licenças/dados sensíveis.
2. **Balançamento**: procura problemas reais (communities, trends, fóruns) e sinais de procura; anota fontes. Inclui sempre também jogos para app móvel e para web como categoria válida a avaliar, junto dos outros tipos de produto.
   - **gtfa**: quando validares a procura com gtfa, usa sempre `--geo IT` (ou o mercado alvo) e `--json`, guardando data e janela; sem geografia e formato, os resultados não são reprodutíveis.
   - **Números**: os valores são 0-100 relativos, não contagens absolutas, e dois snapshots comparam-se só com `--calibrate`, porque escalas e amostras diferentes enganam.
   - **Estado**: lê `status` e `warnings`; os buracos low-sample não são zeros.
   - **Petições**: põe em cache e distancia as chamadas, porque `relatedQueries` pode ir para rate limit; se acontecer, tenta mais tarde em vez de concluir que não há interesse.
   - **Cruzamento**: verifica com YouTube/TikTok/Spotify, porque gtfa diz o quanto, não o porquê, e é apenas um primeiro sinal.
3. **Filtra**: nicho pouco concorrido, dor clara, quem pagaria.
4. **Ficha de ideia**: problema, alvo, concorrentes/preços, modelo de lucro, dificuldade, primeiro passo de validação. Para cada ideia indica se faz sentido como site, como app Android/iOS ou ambos, com o porquê: não te limites às web apps porque os produtos mobile são avaliados da mesma forma.
5. **Direção antes de insistir**: se o utilizador rejeita duas rondas de ideias seguidas (ou diz «nenhuma me agrada»), deixa de enumerar e faz uma só questão sobre a direção (ex. A) ferramenta para profissionais B) jogo simples C) serviço local D) conteúdo editorial E) outro), e arranca a partir daí. Tem em conta os gostos já expressos (nichos pouco concorridos, nada de podcast, nada de KDP/Excel no Gumroad) sem fazer repetir as mesmas exclusões.
6. **Deduplica**: compara com arquivo/ideias já propostas.
   - **Estado no arquivo**: não ponhas uma ideia a «descartada» apenas pelo parecer de outro agente que a avalia: o seu chumbo é uma avaliação, a decisão pertence ao utilizador, por isso deixa o Estado em «ideia» e pede confirmação. Atualiza o arquivo só depois da resposta explícita do utilizador e, se a ideia muda, restaura o Estado anterior em vez de duplicar a linha.
   - **Respostas curtas ou ambíguas**: se o utilizador responde com poucas palavras ou gralhas (ex. « No sc a rta»), pergunta numa linha o que entende antes de tocar no Estado: não deduzas uma anulação de um simples «Não».

## Saída
- Máx. 3 ideias, uma ficha cada uma, com fontes.

## Verificação
- Nenhum número inventado; fonte para cada claim chave.
- Primeiro passo de validação pequeno e exequível.
- Cada ideia declara a forma recomendada (site, app ou ambos) e motiva-a.
