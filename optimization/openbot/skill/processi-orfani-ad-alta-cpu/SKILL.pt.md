---
name: Processos órfãos com alta CPU
description: Para e previne processos órfãos que saturam a CPU, reconstruindo a causa a partir dos logs das sessões antes de os declarar irrecuperáveis. Usa-a quando a CPU está a 100%, a load está alta ou ficam loops ativos depois de um teste.
---

## Procedimento

1. **Mede e identifica os candidatos.** Executa `ps -eo pid,ppid,pcpu,etimes,cmd --sort=-pcpu | head -20` e `pgrep -af 'while True'`. Considera suspeito um processo com CPU alta, PPID 1 (órfão adotado pelo init) e comando de loop.
   - Regra: um loop infinito não termina e não produz trabalho útil, por isso não esperes que feche sozinho.

2. **Reconstrói a origem antes de declarar irrecuperável.** Lê a hora de arranque com `ps -o lstart= -p <pid>`, depois procura o comando e esse horário nos logs das sessões OpenCode (`/data/.config/OpenBot/logs`, diretório de sessão sob `/tmp/opencode`), no histórico do shell e na base do OpenCode. Compara o número de processos com `nproc`: mais processos idênticos indicam um teste paralelo.
   - Regra: declara o comando irrecuperável só depois de verificar log, histórico e base, e reporta o que encontraste e o que falta.

3. **Termina de forma dirigida.** Usa `kill -TERM <pid>` e, se o processo viver depois de alguns segundos, `kill -KILL <pid>`.
   - Regra: não uses `kill %N`, porque em shells não interativas (`bash -c`) o job control não existe e o kill falha.
   - Regra: não termines processos que não identificaste como loops órfãos.

4. **Previne nos testes.** Lança cada teste com processos longos sob `timeout`, por exemplo `timeout 20 python3 -c 'while True: pass'`; em alternativa guarda os PID de `$!` num array e fecha-os com um trap no fim.
   - Regra: não escondas o erro de fecho com `2>/dev/null`, senão os loops ficam órfãos em silêncio; verifica sempre o exit code.

5. **Verifica a limpeza.** Executa `pgrep -af <pattern>` e verifica que os PID fechados já não apareçam; volta a verificar `ps` e a load.
   - Regra: verifica sempre depois do fecho, porque um kill falhado não produz erro visível.

6. **Automatiza só os casos certos.** Em `scripts/cleanup-tmp.sh` filtra com `ps -eo pid=,ppid=,pcpu=,etimes=,cmd=`, seleciona só os loops exatos órfãos (PPID 1) acima de 80% de CPU durante mais de uma hora e mata-os; assinala todo o resto com PID e comando, pedindo confirmação.
   - Regra: um filtro largo arrisca matar processos legítimos.

7. **Torna a regra permanente.** Adiciona em `AGENTS.md` a obrigação de usar `timeout` ou os PID de `$!` e a proibição de `kill %N` em shells não interativas.

## Como quer o resultado

Escreve em italiano, de forma concisa: primeiro uma linha sobre o que estás para alterar, depois o que fizeste e encontraste. Reporta se era um loop, a origem reconstruída, a prevenção aplicada e a verificação. Não toques dados ou ficheiros sem necessidade e não partilhes chaves nem segredos.

## Verificação

- `pgrep -af` já não mostra os loops fechados e nenhum outro processo foi tocado.
- Load e CPU voltam a descer.
- O filtro automático, provado com dois loops órfãos reais, mata apenas esses.