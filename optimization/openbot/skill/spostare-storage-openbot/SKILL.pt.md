---
name: Mover armazenamento OpenBot
description: "Move o armazenamento do OpenBot para outro disco em segurança:
  fecha os processos, verifica a cópia, renomeia a pasta antiga e cria uma junction,
  confirmando o caminho real antes de declarar o resultado."
---

# Mover o armazenamento OpenBot

## Procedimento
1. **Verifica a cópia.** Copia os dados para o disco novo com `robocopy $old $new /E /XD .venv node_modules` depois de definir `$old = Join-Path $env:USERPROFILE 'OpenBot'` e `$new = 'F:\OpenBot'`. Exclui apenas caches recreáveis. Verifica o código de saída: `<8` é sucesso, `>=8` não. Compara número e dimensão dos ficheiros. Decisão: se faltarem ficheiros ou o código for `>=8`, não renomeies; repete a cópia. Regra: uma cópia incompleta causa perda de dados, porque depois da mudança o caminho antigo deixa de ser lido.
2. **Fecha os processos.** Executa `Get-Process OpenBot,opencode,opencode-pty -ErrorAction SilentlyContinue`. Fecha o OpenBot de fora (Sair) e espera pelo menos 30 segundos. Decisão: se o processo atual for `opencode` ou `OpenBot`, não continues de dentro; a sessão cairia antes da mudança. Faz executar os passos por um script externo ou no reinício. Regra: ficheiros abertos bloqueiam a renomeação e a junction.
3. **Verifica o estado.** Executa `$p = Join-Path $env:USERPROFILE 'OpenBot'; Test-Path $p; Get-Item $p | Select-Object FullName,LinkType,Target; fsutil reparsepoint query $p`. Decisão: se já for uma junction para o caminho novo, para; se existir `OpenBot.old`, verifica que seja um backup; se o caminho novo não existir ou estiver vazio, para.
4. **Renomeia a pasta antiga.** Executa `Rename-Item $p 'OpenBot.old'`. Se receberes Access Denied, volta ao passo 2: um processo ainda mantém os ficheiros abertos.
5. **Cria a junction.** Executa `New-Item -ItemType Junction -Path $p -Target $new`. Regra: usa uma junction, não uma cópia normal, para que o caminho Windows continue válido e os dados fiquem no disco novo.
6. **Verifica o caminho real.** Executa `Get-Item $p | Format-List FullName,LinkType,Target; fsutil reparsepoint query $p; Get-ChildItem $p | Measure-Object` e compara com `$new`. Regra: não declares a mudança feita só porque o comando não deu erro; a cópia pode estar incompleta ou o caminho pode continuar a ser uma pasta normal.
7. **Reabre e valida.** Abre o OpenBot e verifica chats, agentes, memórias, downloads e Shared. Só depois elimina o backup com `Remove-Item (Join-Path $env:USERPROFILE 'OpenBot.old') -Recurse -Force`.
8. **Atualiza as referências.** Procura o caminho antigo em scripts, configurações e variáveis de ambiente, e substitui-o pelo novo. Regra: uma referência antiga traz os dados de volta ao disco local e cria duas cópias divergentes.

## Como o utilizador quer o resultado
Responde em italiano, numa única mensagem breve: **Caminho ativo**, **Dados reais**, **Resultado da verificação**. Se algo estiver bloqueado, diz claramente e indica o passo seguinte.

## Verificação final
- `LinkType` é `Junction` e `Target` é o caminho novo.
- Contagem e dimensão dos ficheiros coerentes entre o backup e o caminho novo.
- O OpenBot reabre e vê chats, agentes, memórias e downloads.
- Nenhum processo ou script usa ainda o caminho antigo.