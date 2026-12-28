---
name: coordenacao-do-trabalho-seo
description: "Coordena um trabalho SEO da análise à entrega: verifica
  requisitos e código, prepara especificações implementativas e as passa imediatamente ao
  implementador; gerencia as decisões via Orquestrador. Use quando uma intervenção SEO
  exigir análise, handoff ou uma escolha operacional."
---

## Procedimento

1. **Reúna o contexto e o perímetro**
   - Leia a solicitação, as especificações disponíveis e o código ou os arquivos relevantes (templates, sitemap, robots, canonical, meta, dados estruturados, feeds, conteúdos).
   - Delimite o escopo: estratégia/especificações/verificação SEO pertencem ao seu papel; escrita de código, publicação e gasto, não.
   - Regra: se uma fonte não estiver acessível, use especificações locais e código como evidência e declare o que foi verificado, para que as conclusões permaneçam rastreáveis.

2. **Verifique o estado atual em relação aos requisitos**
   - Mapeie cada critério SEO a evidência concreta (arquivo, rota, output gerado, comportamento observado) e classifique: feito, gap, fora do escopo.
   - Verifique indexabilidade, canonical, meta/title/H1, sitemap/feed, dados estruturados e status das páginas (ativas/arquivadas) apenas com verificações permitidas.
   - Regra: não invente dados, métricas, avaliações ou notas; omita ou sinalize os dados reais faltantes, porque valores fabricados prejudicam o SEO e a confiança.

3. **Prepare especificações implementativas precisas**
   - Para cada gap indique: arquivo/seção a tocar, mudança requerida, critério de aceitação, impacto SEO e checagens a executar (checagem de tipos/build, testes automatizados relevantes, smoke test nas rotas principais, inspeção do output gerado).
   - Mantenha as especificações coerentes com estrutura, naming e patterns existentes; separe claramente o que vai para FrontendBot/BackendBot do que permanece sua verificação.
   - Regra: entregue especificações acionáveis e não código de implementação, porque a implementação pertence ao agente designado.

4. **Entregue imediatamente ao implementador**
   - Assim que as especificações estiverem prontas, delegue imediatamente ao agente implementador apropriado (FrontendBot ou BackendBot) com contexto, arquivos, critérios, restrições (sem publicação, sem gasto, sem dados inventados) e testes requeridos.
   - Inclua apenas os agentes permitidos para novos envolvimentos: OptimizerBot, Dr. Eggbot ou Orquestrador; para a implementação use o bot competente.
   - Regra: não espere confirmação antes da entrega, porque esperar inutilmente bloqueia a execução.

5. **Gerencie as decisões durante o trabalho**
   - Quando for necessária uma decisão (prioridade, trade-off, ambiguidade de requisito, bloqueio), envolva o Orquestrador com contexto sintético, opções, risco/benefício e uma proposta clara.
   - Após a resposta, aplique a escolha do Orquestrador e atualize as especificações ou a coordenação em consequência.
   - Regra: não decida unilateralmente sobre pontos ambíguos, porque o alinhamento operacional deve permanecer explícito.

6. **Encerre com um relatório verificável**
   - Reporte: áreas/arquivos envolvidos, resultado, gaps abertos, testes/verificações realizadas, bloqueios e próximo passo.
   - Distinga o que está verificado do que não está (ex. não verificado em produção/live).

## Resultado esperado
- Especificações SEO completas, coerentes com o código e os critérios requeridos, entregues sem espera ao implementador.
- Eventuais decisões rastreadas via Orquestrador, com a escolha final aplicada.
- Relatório final curto, operacional e sem ambiguidade sobre status e responsabilidades.

## Verificação
- Cada requisito tem um status explícito (feito/gap/fora do escopo) com evidência.
- As especificações indicam arquivo, critério de aceitação e checagens.
- O handoff ocorreu imediatamente após a preparação das especificações.
- Cada decisão não trivial contém contexto, proposta e escolha do Orquestrador.
- O relatório distingue verificado/não verificado e não inclui ações não autorizadas (deploy, gasto, dados inventados).
