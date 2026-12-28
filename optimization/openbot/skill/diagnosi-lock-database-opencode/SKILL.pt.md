---
name: Diagnóstico do bloqueio da base de dados OpenCode
description: Diagnostica um turno do OpenCode falhado com erro de gravação ou de
  lock na base SQLite local, distinguindo a concorrência de escrita de um erro de
  modelo. Usa-o quando vários agentes em paralelo produzem turnos perdidos,
  bloqueios ou encerramentos anómalos.
---

# Diagnóstico do bloqueio da base de dados OpenCode

## Procedimento

1. **Reconhece o sintoma**: turno não gravado no armazenamento do OpenCode ou mensagem de base de dados bloqueada. Regra: trata-o como concorrência SQLite, não como erro de modelo, porque o turno foi executado e apenas a escrita falhou; não repeties com outro modelo.
2. **Identifica a base**: `/data/.local/share/opencode/opencode.db`. Regra: não toques `/data/.config/OpenBot/openbot.db`, que contém os consumos dos agentes e deve ser aberta apenas em somente leitura (`mode=ro`).
3. **Inspeciona os logs e o tamanho**: verifica o tamanho do ficheiro (`ls -lh`, `du -h`), procura as ocorrências de lock no log do OpenCode e conta-as por intervalo horário. Regra: correlaciona os picos com rotinas ou loops em execução, porque o lock dura mais com turnos longos e paralelos.
4. **Não lances `opencode stats`** nesta base: é lento e mantém o servidor ocupado.
5. **Mapeia a concorrência**: agentes ativos, rotinas em paralelo, servidores MCP carregados por agente. Regra: cada MCP adiciona linhas escritas no `kv` em cada turno.
6. **Reduz as escrituras paralelas** por ordem de impacto:
   - move as rotinas pesadas para threads (`runIn: "thread"`) para que cada run arranche de um contexto curto;
   - põe em pausa ou elimina os loops que falham continuamente, sobretudo os que exigem uma ação humana;
   - corta os MCP não usados por agente, deixando só os que o trabalho usa;
   - baixa o número de agentes executados em paralelo.
7. **Para uma base parada ou demasiado grande**: para o servidor OpenCode, executa `VACUUM` (e uma eventual limpeza da cache dos esquemas MCP) e reinicia. Regra: faz isto com o servidor parado, senão o lock piora; verifica também o espaço livre em disco.
8. **Avalia os fixes estruturais**: retry com backoff exponencial nos timeouts de lock, sharding por sessão ou por árvore de sessões, atualização do OpenCode. Regra: a versão instalada pode não repetir os locks, portanto verifica a versão e considera a atualização.
9. **Se o bloqueado é o turno de outro agente**: não repitas o mesmo pedido; lê os passos e as evidências já produzidas, completa o resto e pede apenas a parte que falta.
10. **Verifica depois das alterações**: volta a conferir o log para novas ocorrências de lock, compara os turnos falhados e mede os tokens por chamada dos agentes pesados.

## Formato do resultado

- Mensagem breve em italiano (máximo dez linhas): causa (lock SQLite), o que já foi aplicado, o que resta fazer.
- Tabela para os agentes anómalos: agente | tokens por chamada | causa | ação.
- Distingue sempre o erro de modelo do erro de armazenamento e não atribuas os bloqueios aos prompts.
- Para despesas, envios, acessos ou ações irreversíveis, prepara a proposta e pede confirmação.

## Verificação

- Nenhuma nova ocorrência de lock no log após as alterações.
- Menos turnos falhados e menos tokens por chamada nos agentes pesados.
- `opencode.db` estável em tamanho e `openbot.db` intacto, nunca modificado.
