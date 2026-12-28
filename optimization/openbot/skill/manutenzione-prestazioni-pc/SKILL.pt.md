---
name: Manutenção de desempenho do PC
description: "Executa a manutenção do desempenho do PC Windows: mede a RAM e o espaço em C e F, identifica o disco físico por trás de cada letra, limpa apenas temp e cache regeneráveis e move para F apenas dados frios, deixando uma junction e verificando a cópia. Não toca dados em uso, ficheiros do sistema nem o microSD E; o pagefile fica em C. Usa-a quando for preciso libertar espaço ou controlar RAM e discos, também como rotina periódica."
---

# Manutenção de desempenho do PC

## Procedimento

1. **Mede C e F e identifica os discos.**
```powershell
$os = Get-CimInstance Win32_OperatingSystem
[math]::Round($os.TotalVisibleMemorySize/1MB,2)  # RAM totale GB
[math]::Round($os.FreePhysicalMemory/1MB,2)      # RAM libre GB
Get-Volume -DriveLetter C,F | Select DriveLetter,FileSystemLabel,Size,SizeRemaining
Get-Process | Sort WorkingSet64 -Descending | Select -First 10 Name,@{n='MB';e={[math]::Round($_.WorkingSet64/1MB)}}
Get-Volume -DriveLetter F | Get-Partition | Get-Disk | Select Number,FriendlyName,BusType
```
- Não leias nem meças E: é um microSD, cada acesso consome-o e atrasa-o.
- Antes de mover dados para outra unidade, verifica que disco físico existe por trás da letra: F pode ser um disco virtual cujo ficheiro reside no microSD, lentíssimo e com risco de desgaste.
- Regista os valores iniciais antes de cada alteração para calcular o espaço libertado.

2. **Identifica os candidatos.**
- Limpeza: `$env:TEMP`, `C:\Windows\Temp`, cache de browsers e ferramentas, cache de pacotes, prévias, atualizações já instaladas. Só conteúdo regenerável.
- Movimentação para F: apenas dados frios, isto é arquivo, backup, documentos antigos e instaladores já descarregados que nenhum processo usa.
- Nunca movas para F cache, temp, perfis de browser, programas instalados ou pagefile: o pagefile fica em C.
- Não tocar: dados OpenBot em uso, ficheiros do sistema, programas instalados, drivers, dados pessoais, disco E.
- Se um ficheiro estiver bloqueado ou pertencer a um processo ativo, salta: forçar a remoção corrompe o estado da aplicação.

3. **Limpa.**
- Fecha ou pede para fechar as apps desnecessárias.
- Usa `Remove-Item -Recurse -Force -ErrorAction SilentlyContinue` apenas dentro das pastas temp/cache identificadas.
- Não uses `-Force` em pastas do sistema ou caminhos não verificados.
- Verifica o resultado e soma os bytes libertados.

4. **Move para F apenas dados frios, com junction.**
- Confirma que a pasta não seja usada por um processo ativo: se estiver em uso, para a cópia e deixa tudo intacto em vez de forçar.
- Verifica que F tenha espaço livre suficiente.
- Calcula o tamanho: `Get-ChildItem <src> -Recurse -Force | Measure-Object Length -Sum`.
- Copia preservando atributos: `robocopy <src> <dst> /E /COPY:DAT /DCOPY:DAT /R:1 /W:1`.
- Verifica número de ficheiros e tamanho total (ou hash) entre origem e destino. Se diferirem, para e deixa tudo como está: sem cópia idêntica não podes voltar atrás.
- Renomeia o original para `<nome>.old` e cria a ligação: `New-Item -ItemType Junction -Path <src> -Target <dst>`.
- Verifica que o caminho original funcione e que os dados sejam legíveis.
- Elimina `.old` só depois do ok do utilizador: é a rede de segurança.

5. **Registo e resumo.**
- Escreve o detalhe (valores iniciais e finais, ações, erros) no log em F, reutilizando o ficheiro existente se houver.
- Não escrevas credenciais, chaves nem dados pessoais no log.
- Manda apenas uma mensagem breve: RAM total e livre, espaço livre em C e F, espaço libertado, o que foi movido ou saltado.

6. **Reinício.**
- Se for preciso um reinício, propõe-o e explica porquê: não reinicies por conta própria porque interrompes o trabalho do utilizador.
- Depois do reinício, lê o log e confirma o resultado antes de declarar o trabalho concluído.

7. **Recorrência, só se pedida.**
- Regista uma tarefa planificada de 12 em 12 horas, por exemplo com `Register-ScheduledTask` e `New-ScheduledTaskTrigger -Once ... -RepetitionInterval (New-TimeSpan -Hours 12)`, com os privilégios adequados.
- Faz executar o script de forma não interativa e com log em F.
- No fim verifica com `Get-ScheduledTask` e `Get-ScheduledTaskInfo` que a tarefa exista e que o resultado seja `0`.

## Como quer o resultado
- Uma só mensagem em italiano, breve: valores medidos, espaço libertado, ações feitas e coisas saltadas.
- O detalhe técnico fica no log em F.
- Nenhuma alteração irreversível sem ok: nada de reinício automático, nada de apagar a cópia `.old`.
- Em F mantém só dados frios; os dados vivos e o pagefile ficam em C.
- Exclui sempre E.

## Verificação
- Rele o log e verifica que não contenha erros.
- Verifica que cada junction aponte para o destino e que o caminho original esteja acessível.
- Reconfere RAM e espaço livre em C e F: o delta deve corresponder ao reportado.
- Se um passo falhou, declara-o e deixa o sistema no estado anterior.