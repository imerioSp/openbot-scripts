---
name: Limpeza de branches e deployments
description: "Executa a limpeza periódica das branches do Git e dos deployments
  da Vercel com mais de 7 dias: elimina só os seguros, lista os a decidir e
  reporta os eliminados e os saltados com o motivo. Use-a para as limpezas
  semanais aprovadas ou quando for necessário libertar branches e previews
  obsoletos."
---

# Limpeza de branches do Git e deployments da Vercel

## Procedimento

1. **Inventário GitHub.** Lista os repos do utilizador: exclui forks, arquivados e sem push recente. Usa o servidor MCP do GitHub; se faltar um tool, usa o conector do GitHub da Composio já autorizado.
   - Não contornes um tool em falta com a shell: as eliminações devem passar por um conector autorizado e rastreado.

2. **Dados por repo.** Para cada branch não-default anota: data do último commit, se está protegida, estado da PR ligada (aberta/fechada/mergiada) e se o tip da branch coincide com a head da PR.
   - Se a API não devolve a data, marca a branch como «sem data»: não adivinhes e não a elimines.

3. **Decisão.** Elimina uma branch só se todas as condições se verificam: último commit >7 dias, não protegida, não default, PR mergiada cujo tip coincide com a head.
   - Nunca elimines default, protegidas ou com PR aberta.
   - PR mergiada mas com commits extra depois do merge (tip ≠ head): não elimines, assinala.
   - Branches antigas não mergiadas: lista-as apenas.

4. **Eliminação.** Executa os delete com o tool disponível. Se o servidor MCP do GitHub não tem o delete, usa o conector do GitHub da Composio. Se nenhum dos dois tem o delete, para e reporta que tool é necessário.
   - Não uses a shell para suprir, porque contorna permissões e rastreio das ações.

5. **Verificação das branches.** Recounta as branches por repo antes e depois; confirma o número eliminado, os erros e que as default e protegidas ainda existam.

6. **Vercel.** Lista os deployments por projeto. Nunca toques: deployments de produção, deployments ligados a domínios personalizados, os 5 deployments mais recentes por projeto. Elimina só previews com mais de 7 dias.
   - Se o conector da Vercel não está ligado ou falta o tool de delete, reporta e salta: não contornes.
   - Os deployments antigos de produção ficam, mesmo que muito antigos.

7. **Reporte.** Lista os eliminados por repo, os saltados com motivo (não mergiadas, PR aberta, tip ≠ head, sem data, protegidas) e os deployments tocados. Termina com `✅ **Trabalho concluído**` ou `⏳ **Trabalho em curso**` com o motivo.

## Formato do resultado

- Reporte breve em português, lista com marcadores: primeiro os eliminados, depois os saltados com motivo.
- Não peças confirmação pelo que a rotina já aprovou; pede só nos casos ambíguos.
- Não listes branches ou deployments intactos, salvo como «saltados com motivo».

## Controles finais

- Contagem de branches antes/depois coerente com o número declarado.
- Branches default e protegidas ainda presentes.
- Nenhum deployment de produção ou com domínio personalizado eliminado.
- Última linha exatamente `✅ **Trabalho concluído**` ou `⏳ **Trabalho em curso**` com o motivo.