---
name: Limpeza segura de ficheiros antigos
description: Liberta espaço num servidor Linux eliminando com segurança pastas e
  caches com pelo menos 5 dias e checkouts Git principais já enviados (push) e
  reconstruíveis. Use-a quando o disco estiver cheio ou para uma limpeza
  periódica de /tmp, worktrees e caches, sem tocar ficheiros em uso nem dados
  não guardados.
---

# Limpeza segura de ficheiros antigos

## Procedimento

1. **Mede antes de tocar em nada.** Executa `df -h` e anota espaço usado/livre e percentagem; depois `du -sh <zona>` nas zonas candidatas. Sem a medida inicial não podes demonstrar quanto libertaste.
2. **Lista as zonas candidatas**, normalmente: `/tmp`, worktrees sob `/tmp/opencode`, caches de npm (`_cacache`, `_npx`), outras caches de pacotes. Não alargues para outras zonas sem motivo.
3. **Para cada pasta verifica as condições antes de a eliminar.** Se faltar uma só, salta-a.
   - **Mais antiga que 5 dias** (limiar mínimo): verifica a data de modificação, ex. `find <dir> -maxdepth 0 -mmin +7200`. Uma pasta modificada recentemente pode ainda estar ativa.
   - **Não aberta por processos**: usa `lsof +D <dir>` ou `fuser -m <dir>`. Se algum processo a mantém aberta, salta-a mesmo que seja antiga.
   - **Nenhuma alteração Git não guardada**: se for um worktree, `git -C <dir> status --porcelain`. Se a saída não estiver vazia, salta-a.
4. **Checkouts Git principais: elimina-os também se forem mais recentes que 5 dias, desde que já estejam enviados para o GitHub.** Verifica todas as condições: sem uso, limpos (`git status --porcelain` vazio), sem stash (`git stash list` vazio), ramos e tags todos presentes no remoto (compara `git branch -vv` e `git tag` com `git ls-remote`), nenhum ficheiro sensível (segredos, `.env`, chaves, bases de dados). Se faltar uma condição, salta-o; um repo com commits apenas locais ou com stash fica sob a regra dos 5 dias.
5. **Nunca toques nas cópias de trabalho de outros agentes com alterações não guardadas**, mesmo muito antigas: são dados irrecuperáveis. **Nunca elimines ficheiros ou pastas das competências nem o ficheiro de instruções do agente**: exclui qualquer nome que comece por `skill` (incluindo rascunhos, versões antigas ou ultrapassadas) e o ficheiro de instruções do agente (ex. `AGENTS.md`); se uma competência já não serve, desativa-a ou atualiza-a em vez de a eliminar, porque eliminá-la retira capacidades necessárias aos agentes. Exclui sempre também browsers de teste (`ms-playwright`, `puppeteer`, Chrome headless), bases de dados, configurações, segredos, workspaces dos agentes e arquivos de backup. Não os toques mesmo que sejam antigos: servem aos tools ou só são reversíveis se forem conservados.
6. **Conserva as caches `uv` e `pip` recentes** (ficheiros com menos de 5 dias): regeneram-se sozinhas mas atrasariam as próximas instalações.
7. **Pede confirmação pelo que é ambíguo ou grande.** Se uma pasta ultrapassa cerca de 1 GB, for um arquivo ou não souberes o que contém, reporta-a ao utilizador e espera o OK antes de a eliminar.
8. **Elimina só as pastas confirmadas**: `rm -rf <dir>` uma a uma, nunca com um glob amplo. Para as caches podes eliminar só os ficheiros antigos: `find <cache> -type f -mmin +7200 -delete`. Para um worktree Git usa `git worktree remove <dir>` em vez de `rm -rf`, assim os metadados Git ficam coerentes.
9. **Se a limpeza for automatizada, atualiza a rotina e os scripts existentes** em vez de criar novos: duas versões com limiares diferentes continuariam a eliminar com a regra errada. Alinha o limiar para 5 dias. Depois da alteração verifica a sintaxe do script (ex. `bash -n <script>`) antes de reativar a rotina.
10. **Mede depois.** Executa `df -h` de novo, calcula os MB/GB libertados e verifica que os processos em curso continuem a funcionar.

## Como o utilizador quer o resultado

- Resposta curta em português com uma tabela: zona, quanto libertado.
- Linha final com o disco antes/depois (ex. de 60% para 52%, GB usados e livres).
- Lista explícita das pastas saltadas, cada uma com o motivo (em uso, alterações Git não guardadas, demasiado recente, backup a conservar).
- Aviso se o disco continuar acima dos 75%.

## Como verificar

- `df -h` mostra realmente o aumento esperado de espaço livre.
- Os processos que usavam as pastas saltadas continuam ativos.
- Os worktrees e cópias de trabalho conservados continuam com as suas alterações Git, incluindo as de outros agentes.
- Cada pasta saltada aparece no relatório com uma justificação.
- O script atualizado passa o controlo de sintaxe (`bash -n`).