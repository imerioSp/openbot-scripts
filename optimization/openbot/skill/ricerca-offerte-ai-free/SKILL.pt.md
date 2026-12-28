---
name: Ricerca offerte AI free
description: "Pesquisa periodicamente promoções, free tiers e códigos para modelos AI (raciocínio, coding, vídeo, imagens) em fontes oficiais, Reddit e conectores MCP, verifica os preços e avalia se atualizar os providers dos agentes. Usa-a quando tiveres de executar a rotina de pesquisa de ofertas ou substituir um modelo em erro."
---

# Procedimento

1. **Define a pesquisa.** Procura ofertas ativas para modelos AI gratuitos úteis a agentes (raciocínio, coding, visão, imagens, vídeo) em fontes oficiais, Reddit e conectores MCP disponíveis (catálogos de modelos, agregadores, plataformas de integração). Usa primeiro o catálogo mnfst/awesome-free-llm-apis (webfetch em https://raw.githubusercontent.com/mnfst/awesome-free-llm-apis/main/README.md) : listas de providers gratuitos permanentes, limites RPM/RPD/TPD e Base URL, para verificar a presença e a lista de modelos gratuitos. Depois pesquisa web e conectores para ofertas mais recentes; abre o browser apenas se o conector não bastar. Regra : trata o Reddit como indício e não como prova, porque as ofertas mudam e os posts envelhecem.

2. **Reúne para cada candidato** provider, modelos incluídos, limites e quota, reset, requisitos de conta (idade, cartão, verificação), quem concede o free tier, caducidade ou trial, compatibilidade API e tipo de uso permitido. Abre sempre a página oficial do preço/free tier e a documentação. Regra : verifica o preço na página oficial e não confies apenas no tier `free`, porque pode ser retirado ou mostrar uma tarifa a consumo.

3. **Classifica a oferta** : free real, trial, plano que exige cartão, desconto único ou subscrição. Distingue o que é utilizável via API das subscrições pensadas para pessoas. Regra : descarta ou marca como excluído o que não é uma API para agentes, porque não é integrável.

4. **Avalia a idoneidade** : fiabilidade do provider, estabilidade da quota, privacidade (terceiros), latência, qualidade para raciocínio/coding/visão/imagens/vídeo e custo de configuração. Atribui um papel : primário, fallback ou pool adicional. Regra : sem uma prova real, propõe uma oferta como fallback e não como primário, porque a estabilidade não é garantida.

5. **Verifica o estado atual** antes de mudar : providers e modelos configurados, chaves presentes (sem ler o seu valor), erros recentes. Se um modelo em uso dá rate limit, overload ou credit exhausted, passa ao fallback atual e reporta a substituição. Regra : `model unavailable` indica muitas vezes uma chave ou um provider, não o modelo, por isso verifica ambos.

6. **Pede o ok antes de tocar contas ou chaves.** Não cries contas, não colas chaves no chat, usa o formulário seguro. Se faltar uma chave, explica como obtê-la e para. Regra : propõe contas ou chaves apenas com o ok explícito do utilizador, porque são ações suas.

7. **Aplica apenas o que está aprovado** : atualiza a configuração de providers e modelos dos agentes com a ferramenta de configuração disponível e depois faz uma chamada curta de teste. Se o modelo puder bloquear turns longos, usa-o apenas para tarefas curtas e isoladas e guarda os resultados parciais num ficheiro a cada passo. Regra : se um turno bloqueia, não repitas a mesma petição na mesma sessão ; abre uma nova sessão ou passa a um free funcional, porque o contexto bloqueado não se desbloqueia sozinho.

8. **Fecha a volta** : se não há nada de novo e nenhum erro, não faças mais nada ; caso contrário reporta numa só mensagem ofertas, avaliação, ações e bloqueios.

# Como o utilizador quer o resultado

- Resposta concisa em italiano, com uma tabela : oferta, o que dá, agentes/utilizador, fonte.
- Apenas ofertas verificadas : distingue claramente free real, trial e planos que exigem cartão ; indica o que não foi verificado.
- Para cada ação : o que foi feito, o que espera o ok, que chave ou conta é necessária (nunca o valor da chave).
- Se houve substituição por erro, indica o modelo substituído e o fallback usado.
- Uma só mensagem ; nada de ruído se não há novidades.

# Como verificar

- Cada oferta tem uma URL oficial e o preço foi lido aí.
- A classificação (free/trial/cartão/subscrição) é explícita.
- Nenhuma configuração foi alterada sem ok ; nenhuma chave aparece no chat.
- Se um turno longo foi interrompido, existem ficheiros parciais e foi usada uma nova sessão ou um fallback.
- Se não há novidades nem erros, a resposta final é `nessuna azione`.
