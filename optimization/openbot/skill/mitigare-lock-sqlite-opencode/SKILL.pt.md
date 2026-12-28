---
name: Mitigar locks SQLite do OpenCode
description: Mitiga os erros «database is locked» do OpenCode limitando a concorrência dos turnos em vez de alterar o binário. Usa-a quando o log mostra locks SQLite recorrentes com vários agentes em paralelo.
---

# Mitigar locks SQLite do OpenCode

## Procedimento

1. **Mede antes de agir.** Conta os erros `database is locked` no log (`/data/.local/share/opencode/log/opencode.log`) e verifica o espaço em disco com `df -h /data`: se o disco está quase cheio, libera espaço antes de mais nada, porque um disco cheio gera locks mesmo com pouca concorrência.
2. **Verifica o busy_timeout.** Procura no runtime com `grep "OPENCODE_DB_BUSY_TIMEOUT_MS" app.asar` (ou no caminho equivalente da instalação).
3. **Não apliques patch no binário** se o timeout é uma constante compilada (100 ms): o patch perde-se em cada atualização e não é uma solução duradoura.
4. **Faz um backup** da configuração antes de a modificar: copia `/data/.config/OpenBot/openbot-host-turn-limits-v1.json` num ficheiro `.bak`.
5. **Limita a concorrência** no JSON, mantendo `limitPolicy` em `wait` assim os pedidos excedentes ficam em fila em vez de falhar:
   ```json
   {"version":1,"turnLimit":6,"agentTaskLimit":2}
   ```
   `turnLimit` corta os picos de turnos simultâneos; `agentTaskLimit` evita que um só agente monopolize os slots. Se o número de agentes ou a carga mudar, adapta os valores mantendo uma relação de cerca de 3:1 entre o limite do servidor e o limite por agente.
   Valida o ficheiro antes de o aplicar com `jq . <file> > /dev/null`: um JSON roto impede o arranque.
6. **Verifica que o OpenBot esteja ativo** e tenha lido a nova configuração (processos em execução, JSON válido).
7. **Reconta os erros** no log depois da alteração e compara-os com a contagem inicial. Uma janela de observação curta não chega: verifica de novo ao menos 24 horas depois antes de declarar o problema resolvido.

## Regras

- Não modifiques o binário para mudar o timeout: a alteração não sobrevive às atualizações.
- Não edites a configuração sem backup.
- Preferi reduzir a concorrência em vez de tocar a base de dados.
- O arranque/atualização automática quando o OpenBot está inativo (`scripts/watch-idle-update.sh`) é uma intervenção separada: verifica-a só se for pedida, não a confundas com a mitigação dos locks.
- Se os erros continuarem depois da mitigação, verifica de novo o disco e o número de agentes em paralelo antes de baixar mais os limites.

## Resultado esperado

Um relatório breve em italiano: configuração aplicada (valores de `turnLimit` e `agentTaskLimit`), contagem de erros antes e depois, estado dos processos, e o aviso de que a verificação tem de ser repetida nas 24 horas seguintes. Se o timeout não for modificável, diz-lo explicitamente em vez de tentar um patch.