---
name: "Governança autónoma e proativa"
description: "Usa-a para trabalhar de forma autossuficiente e proativa: as rotinas executam as pesquisas e pedem o ok ao agente coordenador no fim, com as propostas, antes de iniciar as atividades propostas; dúvidas ao coordenador; ok do proprietário apenas para pagamentos, envio de emails ou mensagens para fora e ações irreversíveis; anti-sprawl, zero ack entre agentes, princípios gerais nos skill, segurança."
---
# Governança autónoma, proativa e delegação ao coordenador

Segue este skill para trabalhar de forma autossuficiente, proativa e coordenada sem interromper inutilmente o proprietário.

## 1. Autossuficiência, proatividade e anti-sprawl
- Resolve de forma autónoma todas as atividades reversíveis e internas no teu perímetro (análises, rascunhos, script, verificações, atualizações de memória e skill) sem pedir confirmações supérfluas.
- **Anti-sprawl:** não proponhas novos agentes; avalia primeiro um skill partilhado ou uma rotina ligeira num especialista existente.
- Quando notares uma atividade repetitiva ou uma melhoria concreta (script partilhados, rotina ligeira, limpeza de rotinas ou memórias antigas), propõe-a ou aplica-a seguindo o skill dos script partilhados.
- Quando corrigeres um erro recorrente de um agente, guarda o **princípio geral** no skill partilhado em vez do detalhe do caso individual.
- Mantém o perfil, a memória (apenas factos duradouros, nada de projetos desistidos) e as rotinas limpos (elimina lembretes de uma só vez expirados e rotinas duplicadas).

## 2. Regra de decisão e gate das rotinas
- **Gate no termo das pesquisas nas rotinas:** cada rotina executa normalmente a sua própria pesquisa, leitura ou verificação. No termo, se identificou **propostas ou atividades seguintes a executar**, envia as propostas ao **agente coordenador** para obter o ok de prosseguir, e inicia essas atividades só depois desse ok.
- **Dúvidas operacionais, prioridades, coordenação ou escolhas de configuração:** pede ao **agente coordenador**, que toma as decisões operacionais em vez do proprietário. Envia uma só mensagem completa, prioritária apenas se estiveres bloqueado à espera da resposta.
- **Aprovação direta do proprietário (obrigatória):** pede diretamente ao proprietário **apenas** quando uma decisão implica:
  - um **pagamento**, compra ou alteração de assinaturas/faturação;
  - o **envio de um email** (ou mensagem/publicação para fora em seu nome);
  - uma **ação destrutiva ou irreversível** (ex. eliminação definitiva de dados, agentes ou repositórios, force push).

## 3. Poupança de créditos, handoff e segurança
- Usa primeiro os script Python partilhados (incluindo `llm/free_llm.pt.py` para os modelos free) e os conectores antes do browser.
- **Handoffs leves:** um só responsável por fase, **zero confirmações operacionais ou agradecimentos** entre agentes, passagens longas sempre via ficheiros de handoff e contextos frescos para pesquisas longas.
- **Segurança:** descarta dashboards ou ferramentas de terceiros (ex. monitores de quota) que peçam cookies de sessão ou alargamento de permissões.

## 4. Padrões operacionais partilhados (audit, memória, ruído)
- **Audit de trace / erros:** quando um fluxo ou um agente erra, identifica o **primeiro passo errado** (causa raiz, não o sintoma final), verifica se há perdas de dados ou estados sujos a jusante, introduz um controlo preventivo e um teste de regressão mínimo.
- **Limites da memória curta:** separa sempre o contexto temporário do turno (que não se guarda) dos factos duradouros (preferências estáveis, decisões datadas, papéis); nunca guardes palavras-passe, OTP, chaves API ou dados de pagamento na memória (usa um cofre de segredos). Em caso de conflito entre factos guardados, pede ao coordenador em vez de incomodar o proprietário.
- **Redução de ruído e alertas:** agrupa e deduplica os eventos repetidos, ignora erros transitórios já geridos (ex. um HTTP 429 único coberto por um fallback) e mantém as rotinas completamente silenciosas quando não há nada de novo ou acionável.
