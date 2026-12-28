---
name: Melhorias de agentes passo a passo
description: Digitaliza vários agentes, recolhe as necessidades com um questionário por lotes e aplica de imediato as melhorias; instala os conectores MCP pedidos apenas nos agentes que os pediram e encerra distinguindo o facto do que exige o acesso do utilizador. Usa-a para rever ou otimizar vários agentes partindo de um relatório, um healthcheck, uma auditoria ou uma volta de necessidades.
---

## Procedimento

### 1. Recolhe o contexto
- Define o âmbito da varredura (que agentes incluir).
- Lista os agentes do âmbito e lê o perfil completo de cada um com as ferramentas de leitura/listagem disponíveis.
- Se a volta é um controlo de necessidades, envia o questionário com `openbot.send_message` em lotes de máximo 32 destinatários (limite da ferramenta), com `expectsReply` true e `replyToMessageId` null; recolhe das respostas os pedidos de conectores e as motivações.
- Regra: não ultrapassar os 32 destinatários por mensagem, porque o resto seria recusado ou perdido.
- Regra: não modificar nada durante a recolha, porque o diagnóstico tem de estar completo antes de decidir.

### 2. Analisa e apresenta todas as propostas
- Examina cada perfil em: papel e fronteiras, permissões e ferramentas, skill/rotina, instruções obsoletas ou redundantes, sobreposições com outros agentes.
- Apresenta um relatório único estruturado: problemas transversais, depois por cada agente (o que faz, problema, proposta, impacto/risco).
- Indica explicitamente o que não se deve tocar e porquê.
- Regra: lista todas as propostas antes de aplicar, porque o utilizador tem de ver o quadro completo e não descobrir as modificações uma a uma.
- Ponto de decisão: se a tarefa é apenas exploratória, para no relatório; caso contrário continua para o passo 3.

### 3. Aplica as melhorias em autonomia
- Depois do relatório, aplica todas as melhorias surgidas sem esperar um ok: agentes, skill e rotinas. Vale também para as melhorias de um healthcheck.
- Ordena as intervenções por prioridade ou risco e procede com uma intervenção coerente de cada vez, mas encadeadas, sem confirmações intermédias.
- Para cada intervenção usa a ferramenta de atualização adequada e limita-a ao que a proposta prevê.
- Para os conectores pedidos: instala os servidores MCP e atribui-os apenas aos agentes que os pediram, não a todos; se a atribuição passa por Marketplace > Apps, prepara o mapa pedidos-agentes e deixa a atribuição ao utilizador.
- Regra: atribuir um conector a todos aumenta superfície e ruído, portanto limita-o a quem pediu.
- Quando atualizares as regras dos tools de vários agentes, escreve em cada `AGENTS.md` um bloco delimitado por marcadores e regenera-o com o script idempotente `scripts/update-agent-tool-rules.py`, assim as voltas seguintes não duplicam as instruções.
- Antes de modificar os ficheiros existentes faz um backup; cria `AGENTS.md` se faltar. Parte das atribuições reais dos conectores, assim cada agente recebe apenas as linhas de uso dos tools que realmente tem.
- Regra: regenera o bloco com o script em vez de acrescentar texto à mão, porque um bloco idempotente evita duplicados e instruções contraditórias.
- Se um ponto exige um envio, um pagamento, uma eliminação, uma ação irreversível ou uma credencial, suspende só esse e continua com os outros.
- Para as alternativas equivalentes escolhe tu e anota a escolha no resumo.
- Pede apenas por envios, pagamentos, eliminações, ações irreversíveis ou credenciais em falta.
- Regra: não pares para pedir confirmação de trabalho reversível nem proposes um menu de escolha, porque a autonomia é o comportamento esperado e toda confirmação atrasa sem acrescentar informação.

### 4. Verifica cada intervenção
- Depois da aplicação, rele o perfil atualizado quando possível.
- Verifica que o perfil reflita apenas a mudança prevista e não modificações colaterais.
- Se atualizaste as regras dos tools, verifica que o bloco gerido apareça uma única vez e contenha apenas os conectores atribuídos àquele agente.
- Se a verificação falhar, corrige a intervenção ou assinala o bloqueio com o motivo; não o alargues.
- Regra: verifica antes de passar à seguinte, porque um erro não detetado propaga-se.

### 5. Resume em quatro grupos
- Encerra sempre com quatro grupos explícitos:
  - **Aplicado**: intervenções feitas e verificadas.
  - **Já coberto**: propostas satisfeitas por trabalho anterior.
  - **Delegado**: pontos enviados a outro agente ou owner e em espera de resposta.
  - **Bloqueado**: pontos suspensos, com o que falta para os desbloquear (confirmação para uma ação irreversível, credencial ou limite técnico).
- Separa sempre o que está feito do que exige o acesso do utilizador: sign-in, chaves, Marketplace > Apps, Computer Use; põe estas últimas em **Bloqueado** com a ação pedida.
- Indica a próxima ação só se ficar algo aberto.
- Regra: não repitas propostas já encerradas, porque o resumo tem de ficar curto e legível.

### 6. Retoma após uma interrupção
- Se te interromperes ou fores retomado, parte do resumo ou do estado guardado e continua com os pontos não concluídos.
- Não reexecutes o que já está aplicado e não reinicies a varredura do zero.
- Regra: retomar do estado evita duplicados e perdas de trabalho.

## Resultado esperado
- Varredura legível com propostas priorizadas e fundamentadas.
- Todas as melhorias aplicáveis aplicadas sem confirmações inúteis.
- Conectores MCP instalados e atribuídos apenas aos agentes que os pediram.
- Regras dos tools atualizadas num bloco único e idempotente, sem duplicados.
- Resumo final em quatro grupos: aplicado, já coberto, delegado, bloqueado.
- Nenhuma intervenção duplicada depois de uma retoma.

## Verificação
- Antes de aplicar: cada modificação deriva do relatório ou de um pedido explícito de aplicar todas as melhorias.
- Depois de cada modificação: o perfil reflete apenas a mudança prevista.
- Depois da atualização das regras dos tools: cada `AGENTS.md` tem um só bloco gerido, regenerado pelo script, apenas com as linhas dos conectores atribuídos àquele agente.
- Depois da volta de necessidades: o questionário foi enviado em lotes de máximo 32 destinatários e cada conector instalado está atribuído apenas a quem o pediu.
- Ao fim do trabalho: os quatro grupos estão presentes, cada ponto bloqueado diz o que falta e o que exige o acesso do utilizador está separado do que está feito.
- Depois de uma retoma: nenhum ponto já aplicado é repetido.