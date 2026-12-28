---
name: coordenamento-e-delegacao-ai-bot
description: "Coordena os bots de desenvolvimento quando uma tarefa requer recursos
  faltantes ou um bot está bloqueado: encaminha os bloqueios de ambiente ao Configuratore,
  passa o brief completo a outro bot pronto, rastreia quem tem o quê na fila e
  encerra com uma única mensagem ao usuário. Gerencia as PRs na ordem fix,
  regressão no novo SHA e merge apenas com checks verdes e sem conflitos;
  roteia as reviews pelos canais dos dois projetos. Use quando orquestrar vários
  agentes em repos, PRs, deploys ou rodadas de status em vários canais."
---

# Coordenação e delegação aos bots

## Procedimento

1. Decompõe a solicitação em blocos: o que é necessário, quais dependências, qual bot é competente para cada bloco.
2. Verifique o estado dos bots antes de delegar (pronto, na fila, bloqueado) e mantenha uma tabela de acompanhamento: bloco, bot atribuído, estado, evidência esperada.
3. Se um bloco requer algo que falta no ambiente (biblioteca, tool, credencial, configuração), peça ao Configuratore: um workaround local não escala e suja o repo.
4. Se um bot está bloqueado (provider, timeout, erro interno), não repita a solicitação pela metade nem faça o trabalho você mesmo: passe o mesmo brief, completo, a outro bot pronto e competente, atualizando a tabela. Se o mesmo bot se interrompe duas vezes seguidas no mesmo trabalho longo, não reenvie a mesma solicitação: reduza o turno ao mínimo (uma página ou um site, um único perfil, um teto de issues) e verifique o resultado antes de atribuir a parte seguinte, porque é o turno longo demais que o faz parar.
5. Escreva uma única mensagem por bot, autossuficiente: objetivo, contexto, diff ou arquivos precisos, restrições, critérios de aceitação, o que não fazer (ex. sem merge), evidência solicitada. Se o trabalho requer um login, indique no brief como acessar: com a basic auth do navegador o acesso passa pelo takeover, porque a credencial do Vault não pode ser enviada com submit_secret.
6. Agrupe os passos dependentes: espere o resultado antes de iniciar o bot seguinte, para não sobrepor respostas nem trabalhar sobre estado obsoleto.
7. Gerencie as PRs uma de cada vez: merge apenas se todos os checks estiverem verdes e não houver conflitos; se um teste estiver KO ou houver conflito, não faça merge, decida você quem deve corrigir (DevOpsBot para CI, locks e infraestrutura, BackendBot para o core, FrontendBot para a UI, A11y & UX Writer para acessibilidade e microcopy) e passe o brief.
8. Nas PRs com correções solicitadas imponha sempre esta ordem: o bot competente aplica os fixes, committa e faz push no mesmo branch; depois Test Engineer executa a regressão no novo SHA; só então o PR Approver faz o merge. Se a PR for mergeada enquanto os fixes estão em andamento, não toque no main: abra uma nova PR a partir do branch dos fixes e repita os testes antes do merge.
9. Se a CI falhar com EUSAGE do `npm ci`, regenere o lockfile com a mesma versão de npm usada pela CI (npm 10 no Node 22): um lockfile gerado com outra versão quebra o `npm ci`.
10. roteie as reviews dos dois projetos pelos respectivos canais («Omaggi & Promo - Analisi», «Audit Suite Fiscale») em vez de centralizá-las em você, para que cada projeto tenha um único fio rastreável.
11. Não faça de intermediário para as aprovações: o usuário as pede aos bots.
12. Numa rodada de status em vários canais, leia as mensagens recentes de cada canal com `channel_history` apenas dentro desse canal: do chat principal não funciona, então para os outros canais consulte o banco de dados local do OpenBot em somente leitura. Cruze o lido com o estado real do GitHub, dos arquivos e dos agentes.
13. Envie em cada canal uma atualização breve apenas se houver novidades ou algo para atribuir: se um canal não tem, não envie nada. Quando um membro do canal encerra a tarefa sem resultado escrito, diga isso e não reporte confirmações que não existem.
14. As rotinas recorrentes de um projeto são criadas apenas dentro de uma tarefa iniciada por uma mensagem do usuário no canal do projeto: do chat principal não é possível, então proponha prepará-las lá, uma por canal, com rodada de status e pedidos aos bots.
15. Encerre com uma única mensagem ao usuário: resultado, quem fez o quê, bloqueios, dívida e o que permanece não verificado.

## Regras

- Não faça pessoalmente o que um bot pode fazer: você delega, não substitui, porque o trabalho feito pelo orquestrador perde review e rastreabilidade.
- Não inicie o CodeReviewBot a cada mudança: apenas a pedido do usuário, numa entrega pronta, ou se a CI falhar, para não queimar tokens em código instável.
- Acima de 75 % do limite semanal os bots de desenvolvimento tratam apenas bugs bloqueantes até o reset.
- Chaves de API nunca no chat.
- Nos briefs indique o diff ou o arquivo preciso, nunca «leia a pasta inteira».
- Sem cadeias de mensagens entre bots que se acordam: agrupe os passos no fim do trabalho.
- Não mude uma tarefa já iniciada se não estiver bloqueada.
- Se um conector simplifica o trabalho, proponha-o.

## Como o usuário quer o resultado

- Uma única mensagem final, em português, breve: resultado, tabela de quem fez o quê, não verificados.
- Nenhum trabalho declarado feito sem evidência (link do run da CI, commit, URL, resposta do bot).
- Se um bloqueio for ambiental, diga e indique o fix mínimo.

## Como verificar

- Cada bloco encerrado tem evidência verificável.
- A tabela de acompanhamento não tem blocos órfãos ou sem dono.
- A mensagem final lista explicitamente os não verificados.
- Nenhum bot recebeu dois briefs contraditórios ou incompletos.
