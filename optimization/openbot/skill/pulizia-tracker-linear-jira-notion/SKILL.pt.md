---
name: Limpeza de trackers Linear, Jira, Notion
description: "Rotina de limpeza periódica do Linear, Jira e Notion: elimina apenas tarefas mesmo encerradas ou abandonadas há mais de 7 dias sem alterações, arquiva o histórico recente e preserva o backlog e as funcionalidades previstas. Use-a quando o utilizador pedir para limpar os trackers ou configurar uma rotina diária."
---
# Limpeza de trackers Linear, Jira, Notion

## Objetivo
Remover apenas tarefas mesmo encerradas ou abandonadas, conservar o histórico útil e não tocar no trabalho ainda previsto.

## Critérios de classificação
Aplica sempre `updated` (última alteração), não a data de criação.

| Classe | Condição | Ação |
|---|---|---|
| Elimina | Estado final (Done, Closed, Canceled, Won't Do, Duplicate) ou abandonada, e sem alterações há mais de 7 dias | Eliminação |
| Arquiva | Encerrada ou concluída há 7 dias ou menos | Arquivamento |
| Deixa | Backlog, Todo, Em curso, In review, planeada, funcionalidade prevista, com atribuidor ativo ou links abertos | Nenhuma ação |
| Dúvida | Critérios pouco claros, comentários ou anexos relevantes, ligações a items abertos | Sinaliza, não tocar |

Regra: uma tarefa antiga mas ainda alterada ou planeada não é candidata, porque a idade sozinha não indica abandono.

## Procedimento

1. **Liga-te via MCP** aos conectores do Linear, Jira e Notion. Usa o browser ou as API diretas só se o conector não oferecer a operação, porque o conector é o caminho mais rápido e seguro.

2. **Inventaria em só leitura** para cada plataforma: filtra por estado final ou abandonado e `updated` anterior a 7 dias. Para cada item regista: id, título, estado, última alteração, número de comentários, anexos, subtarefas, links e atribuidor.

3. **Classifica** cada item na tabela Eliminar / Arquivar / Deixar / Dúvida, separando os resultados por plataforma.

4. **Verifica cada candidata antes de eliminar**: abre o detalhe e verifica comentários, anexos, subtarefas, páginas filhas, items ligados e referências de outros items. A eliminação é permanente e leva comentários e histórico, por isso um título promissor não chega.

5. **Faz um dry-run**: mostra a tabela com contagens e ações propostas, e depois pede confirmação explícita. Não elimines nada sem um OK do utilizador ou sem uma regra já aprovada.

6. **Executa primeiro os arquivamentos**, que são reversíveis, e depois as eliminações. Anota para cada id o desfecho (feito, saltado, erro).

7. **Verifica após a operação**: recuenta os items, verifica eventuais erros de permissões ou de bloqueio e confirma que o backlog e as funcionalidades previstas estejam intactos. Se eliminaste items, verifica com uma pesquisa que já não existam. Regista os ids examinados no log compartilhado para não os voltar a propor nas rondas seguintes.

8. **Reporta** uma tabela final por plataforma com eliminados, arquivados, deixados, dúvidas e pedidos ao utilizador.

## Regras por plataforma

- **Linear**: arquiva os Done recentes; elimina só as canceladas, duplicados exatos e templates de onboarding nunca usados. Nos duplicados conserva o item canónico e liga os outros antes de os eliminar, porque senão perdes o contexto.

- **Jira**: prefere o arquivamento à eliminação. Não elimines um parent com subtasks abertas ou encerradas há pouco, porque a operação pode envolver os filhos. Verifica os bugs em estado final e sem atualizações há mais de 7 dias. Se o conector do Jira não oferecer o arquivamento de issues, não o substituas pela eliminação sem o consentimento explícito do utilizador: propõe o arquivamento e procede com a eliminação só após uma confirmação clara. Após a operação verifica com uma pesquisa que as issues já não existam e regista os ids examinados no log compartilhado para não os voltar a propor nas rondas seguintes.

- **Notion**: usa o caixote do lixo (recuperável) em vez da eliminação definitiva. Não elimines uma página com páginas filhas ou bases inline sem as ter inspecionado, porque leva conteúdos ligados.

## Rotina diária

- Faz uma ronda por dia, melhor fora do horário de trabalho (Europe/Rome).
- Em cada ronda analisa só os items em estado final alterados desde a última ronda e os que agora ultrapassam os 7 dias, para evitar trabalho repetido.
- Mantém um log dos ids já examinados: a rotina deve ser idempotente e não voltar a propor os mesmos items.
- Aplica automaticamente só as regras aprovadas; todo o resto fica em dry-run com pedido de confirmação.
- Se a plataforma der erros de bloqueio ou permissões, corta esse ramo e assinala-o em vez de forçar.

## Formato do resultado

```
Plataforma | Id | Título | Estado | Última alteração | Classe | Ação | Desfecho
```
Termina com os totais por classe e as questões abertas.

## Checklist final

- [ ] Critério baseado na última alteração e estado final
- [ ] Cada candidata inspecionada antes da eliminação
- [ ] Histórico encerrado recente arquivado, não eliminado
- [ ] Backlog e funcionalidades previstas intactos
- [ ] Confirmação registada para as eliminações
- [ ] Reporte com desfechos e dúvidas