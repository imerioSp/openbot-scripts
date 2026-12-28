---
name: ripristino-agente-eliminato
description: Recria um agente eliminado por erro com o mesmo perfil, modelo e acessos, recupera rotinas e skills e declara o que não é recuperável. Usa-a quando um agente foi apagado e tem de ser restaurado sem reativar rotinas incompatíveis.
---

# Restauração de agente eliminado

## Procedimento

1. **Identifica o agente eliminado.** Usa o id fornecido pelo utilizador; se faltar, procura no log de eventos por nome e proprietário. Se os resultados forem ambíguos, faz uma só pergunta de esclarecimento. Regra: não declares recuperáveis chat, ficheiros ou memória, porque o apagamento é definitivo.
2. **Recria o agente.** Copia perfil, descrição, modelo/provider e acessos/conectores do agente antigo. Verifica a configuração do novo agente antes de continuar. Regra: não mudes modelo nem permissões, senão não é uma restauração equivalente.
3. **Recupera as rotinas do log de eventos da base de dados.** Filtra os eventos pelo id antigo e reconstrói as rotinas. Regra: não inventes rotinas ausentes; se o log não as contiver, declara-o.
4. **Reatribui as skills.** A biblioteca partilhada fica intacta: reatribui as conhecidas; se a lista exata não for recuperável, atribui as mais adequadas ao papel e diz. Regra: não presents a seleção como a lista original.
5. **Recria as rotinas em pausa e verifica a compatibilidade.** Antes de as ativar verifica sistema operativo, shell e caminhos face ao host. Regra: não atives uma rotina escrita para outro sistema (ex. PowerShell e caminhos Windows em servidor Linux), porque falharia ou poderia mover/apagar dados errados; propõe adaptá-la ou deixá-la em pausa.
6. **Executa um controlo ligeiro.** Atribui ao novo agente uma tarefa breve em apenas leitura para confirmar ambiente e modelo. Regra: nenhuma modificação durante o primeiro controlo.
7. **Reporta ao utilizador numa só mensagem.** Enumera rotinas recriadas, skills reatribuídas, o que se perdeu e as escolhas abertas (adaptar ou deixar em pausa). Regra: nada de chaves nem valores secretos no resumo.

## Como deve ser o resultado

Conciso, em italiano, orientado às ações: o que foi restaurado, o que não é recuperável, o que o utilizador deve decidir. Não prometas uma restauração completa se não o é.

## Verificação

- O agente existe com perfil, modelo e acessos equivalentes.
- As rotinas recuperadas estão presentes, em pausa e já verificadas para SO/shell.
- As skills partilhadas estão atribuídas.
- O utilizador recebeu um resumo único com perdas declaradas e próximas escolhas.
