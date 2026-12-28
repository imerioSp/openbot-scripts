---
name: Distribuição de horários das rotinas dos agentes
description: Redistribui os horários das rotinas dos agentes para evitar
  conflitos, garantindo pelo menos 15 minutos entre um início e outro. Use-a
  quando o usuário pedir para organizar, verificar ou replanejar os horários
  das rotinas.
---

# Distribuição de horários das rotinas dos agentes

## Procedimento

1. **Reúna todas as rotinas de todos os agentes**: para cada uma, leia o nome, o agente, o estado (ativa ou em pausa), a expressão de agendamento e o fuso horário. Use as ferramentas de rotinas do harness para leitura e modificação; se um dado faltar, peça em vez de assumir.
2. **Normalize os horários num único fuso** (Europe/Rome) antes de compará-los. Regra: converta para UTC as rotinas declaradas, caso contrário você cria conflitos falsos ou perde conflitos reais.
3. **Simule os próximos 60 dias** calculando cada horário de início. Regra: respeite o ancoramento real de cada rotina (semanal, dias úteis, mensal, a cada N dias), porque assumir apenas a recorrência semanal falseia a simulação das rotinas mensais.
4. **Ordene os inícios no tempo e identifique os conflitos**: pares que começam com menos de 15 minutos de diferença. Regra: o limite incide sobre os horários de início; se o usuário se refere à distância entre o fim de uma rotina e o início da outra, pergunte antes de prosseguir.
5. **Mova apenas as rotinas em conflito**: escolha o espaço livre mais próximo do horário original e mantenha a frequência, o dia e a faixa horária (manhã, tarde, noite, madrugada). Regra: não reescreva rotinas já separadas por pelo menos 15 minutos, porque uma mudança inútil aumenta o risco de novos conflitos.
6. **Deixe inalteradas as rotinas em pausa**. Regra: uma rotina em pausa não ocupa um espaço, mas tampoco deve ser movida sem pedido.
7. **Aplique uma mudança por vez e simule novamente após cada alteração**. Regra: mover uma rotina pode criar um novo conflito, por isso a verificação deve ser refeita no conjunto atualizado inteiro.
8. **Revereifique os 60 dias** após a última alteração: distância mínima de pelo menos 15 minutos e zero conflitos.
9. **Envie uma única mensagem no chat**, apenas com as rotinas alteradas (agente, rotina, de → para), o número de rotinas inalteradas e as em pausa, e o dia mais carregado com o número máximo de inícios.

## Decisões

- Se o usuário pedir também um controle periódico, crie uma rotina de controle a cada 30 dias num espaço livre, com o mesmo procedimento. Regra: não crie rotinas de controle se isso não foi pedido explicitamente.
- Se não existir espaço livre na faixa horária original, proponha o espaço mais próximo e aguarde a confirmação antes de aplicá-lo.
- Uma ordem explícita do usuário vale como confirmação; para alterações não solicitadas, peça o aval antes.

## Como o usuário quer o resultado

- Português, conciso, uma única resposta: tabela apenas das mudanças no formato `Agente | Routine | Da → A`.
- Nenhuma lista das rotinas já em ordem e nenhum detalhe do processo.

## Como verificar

- Simule novamente: distância mínima ≥ 15 minutos e nenhum par abaixo do limite.
- Compare antes e depois: para cada rotina movida, a frequência, o dia e a faixa horária permanecem inalterados.
- As rotinas em pausa estão idênticas às de antes; o número de rotinas ativas não muda.
- Nenhum horário foi interpretado no fuso errado.
- Se a rotina de controle periódico foi criada, está ativa e num espaço livre.
