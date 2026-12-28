---
name: review-multi-agente-sequenziale
description: "Executa uma revisão multi-agente sequencial: interroga um agente de cada vez, escolhendo-o conforme a necessidade real, pede a cada um uma contribuição essencial para o seu papel e fecha com um único relatório que separa bloqueantes de go-live, dívida declarada e nice-to-have."
---

# Revisão multi-agente sequencial

Usa esta skill quando o utilizador pede uma verificação ou revisão total com vários agentes sobre um projeto ou repo, ou quando deves coordenar vários bots de desenvolvimento sem os envolver em conjunto.

## Procedimento

1. **Fixa o estado de partida** antes de contactar ninguém. Verifica a branch e o último commit (`git log -1 --oneline`, `git status`), PRs/issues abertas (`gh pr list`, `gh issue list`) e a produção (`Invoke-WebRequest` nas páginas-chave, status HTTP e headers). Anota os valores: servem para distinguir novidades de reconfirmações.
   - Não partas de uma suposição: se outro agente já reportou um resultado, verifica-o ou declara-o para reconfirmar, não o copies no relatório.

2. **Escolhe os papéis que servem mesmo** e ordena-os por dependência: primeiro quem verifica o estado operacional e a infraestrutura (CI, deploy, secrets, ambientes), depois quem avalia arquitetura e contratos, depois quem procura gaps de QA e cobertura de testes, por fim quem cuida da qualidade e limpeza do código. Se um papel não tem nada a acrescentar, salta-o.

3. **Interroga um agente de cada vez.** Uma só mensagem por agente, completa e autosuficiente: contexto, pergunta dirigida e formato esperado (`Status`, `Result`, `Evidence`). Põe `priority: false` salvo expectativa bloqueante.
   - Pede a contribuição essencial do seu papel, não uma opinião genérica: o que está verde, o que falta para o go-live, com evidência. Evita pedidos vagos de revisão.
   - Indica ficheiros ou diffs precisos; nunca peças para ler a pasta inteira.
   - Não inicies o agente de code review a cada alteração: só a pedido explícito, numa entrega pronta ou se a CI está vermelha.

4. **Espera a resposta antes de passar ao seguinte.** Não envies um segundo brief enquanto o primeiro está em curso: as respostas sobrepõem-se e não sais a quem atribuir um gap. Escolhe o seguinte conforme o que emergiu (um problema de CSP abre um papel de segurança, um gap de teste abre um papel de QA).

5. **Gere as respostas sem ruído.** Se um agente reconfirma um resultado já conhecido, registra nenhuma novidade e não abras uma nova volta. Se está bloqueado, reporta o bloqueio uma vez com a causa e segue: repetir o mesmo pedido não muda o resultado.

6. **Fecha com um único relatório** ao utilizador, não com várias mensagens nem com uma nova volta entre bots. Três secções fixas:
   - **Bloqueantes go-live**: o que impede a produção, com impacto e fix esperado.
   - **Dívida declarada**: o que pode sair assim desde que documentado em changelog ou ADR.
   - **Nice-to-have**: melhorias que não bloqueiam.
   Para cada ponto: agente que o detetou, evidência (ficheiro, comando, output), esforço estimado se conhecido. Fecha com o que falta ao utilizador: ações que só ele pode fazer (domínio, secrets, aprovações).

## Como o utilizador quer o resultado

- Uma só mensagem final, sintética, em italiano, com as três secções na ordem acima.
- Cada afirmação tem uma evidência verificável; nada de estado deduzido ou copiado de outro agente.
- Não mostres chaves API nem secrets, mesmo parciais.
- Não proponhas uma nova volta de agentes salvo se for imprescindível.

## Verificação antes de entregar

- Estado de produção verificado em direto (status HTTP, não apenas o reporte de outrem).
- Cada papel previsto respondeu ou foi saltado com motivo.
- Nenhum ponto duplicado entre as secções; cada bloqueante é realmente tal.
- O relatório contém as ações pedidas ao utilizador para o go-live.
