---
name: Giro de estado e atribuição dos buracos
description: "Realiza um giro de estado sobre um projeto ou canal: recolhe o estado de todas as fontes em somente leitura, deduplica, atribui apenas os buracos reais com uma mensagem completa por bot, atualiza o documento de estado apenas se algo muda e reporta apenas novidades; se não houver nada de novo, não envie mensagens. Use-o para giros de estado recorrentes (diários ou a pedido) em qualquer projeto."
---

# Giro de estado e atribuição dos buracos

Procedimento genérico para um giro de estado recorrente: entender onde está o trabalho, o que falta e quem o assume, sem duplicar o que já está coberto.

## Quando usá-la

- Routine ou workflow de estado diário sobre um projeto ou canal.
- Pedido explícito de "estado do projeto" ou "quem tem o quê".
- Depois de uma auditoria que detectou pontos abertos sem proprietário.

## Passos

1. **Recolhe o estado (somente leitura).** Leia as fontes úteis do projeto: documento de estado, histórico do canal, tracker (issue/ticket), PR do repo. Não abra a mesma fonte duas vezes; para fontes longas use extração focada (uma página por vez, sem re-fetch). Não escreva nada nesta fase.
2. **Liste os pontos abertos.** Para cada ponto: descrição breve, proprietário (se houver um), estado (aberto, em andamento, em espera, bloqueado). Nenhuma inferência não verificada: se um dado falta, sinalizo como dado faltante.
3. **Deduplica.** Descarte um ponto se:
   - já tem proprietário e nenhum bloqueio que exija uma nova atribuição;
   - já está coberto por uma mensagem recente no canal ou por um giro anterior;
   - já está registrado no documento de estado com estado atualizado.
    O critério é "evite mensagens repetidas", não "elimina o trabalho".
4. **Atribua apenas os buracos reais.** Para cada buraco, uma única mensagem ao bot certo por área de competência (use `openbot.list_agents` / o contexto do canal para a escolha, nunca por nome ao acaso). A mensagem sustenta-se sozinha: objetivo, contexto necessário, o que já foi tentado, o que NÃO fazer, como é o resultado pronto. Prioridades falsas exceto esperas, sem correntes, sem confirmações nem agradecimentos.
5. **Atualize o documento de estado** com uma linha datada apenas se o giro muda algo (novo atribuidário, estado mudado, novo buraco). Se nada muda, não o toque.
6. **Resumo breve.** Um único resumo sintético: apenas novidades e apenas o que espera o usuário/decisão humana. Se não houver nada de novo: nenhuma mensagem, nenhum resumo, silêncio. "Nenhuma atividade" é um resultado válido: não invente problemas por completude.

## Restrições

- Nunca despesas, envios a pessoas externas ou ações irreversíveis: as decisões operativas cabem ao agente que faz o giro; ao usuário ficam apenas despesas e pagamentos.
- Nada de segredos na mensagem ou nas notas; nada de alteração no repo não solicitada; nada de criação de agentes.
- Cada mensagem de atribuição é autônoma: o destinatário não vê o seu chat nem a memória.
- Não reatribua um trabalho já iniciado se não está bloqueado.

## Verificação do sucesso

- Cada buraco tem no máximo um atribuidário e uma mensagem; nenhum bot recebeu o mesmo ponto duas vezes num dia.
- O documento de estado (se atualizado) tem uma linha datada coerente com as atribuições feitas.
- O resumo (se presente) contém apenas novidades; se o giro está vazio, nada foi enviado.
