---
name: secure-code-guidance
description: Revisa ou escreve código Python, JavaScript, TypeScript ou Go usando
  valores seguros por defeito, e revê pull requests a partir do seu HEAD atual
  antes de julgar um diff. Usa apenas para orientação de segurança explícita,
  revisões de segurança ou pedidos de implementação segura, não para revisão de
  código comum.
---

<!-- Modified by OpenBot from OpenAI's security-best-practices skill. See NOTICE.txt. -->

# Orientação de código seguro

Ancora o trabalho no repositório antes de dar conselhos de segurança. Identifica as linguagens, frameworks, pontos de entrada expostos, limites de confiança e regras do projeto aplicáveis.

## Revisão de segurança de um pull request

Quando a tarefa é uma revisão de PR, segue estes passos por ordem:

1. **Parte do HEAD atual da PR, não do SHA indicado no pedido**: a branch pode ter commits novos que resolvem conflitos ou alteram o diff. Usa `gh pr checkout <N>`, ou `git fetch origin pull/<N>/head` e faz checkout desse commit, depois regista `git rev-parse HEAD`.
2. **Lê o contexto da PR antes do diff**: `gh pr view <N> --json title,body,baseRefName,headRefOid,mergeable,mergeableState,statusCheckRollup`. Verifica as revisões e comentários existentes (`gh pr view <N> --comments`, `gh api repos/<owner>/<repo>/pulls/<N>/reviews`) antes de abrir uma issue, para não duplicar uma constatação já reportada.
3. **Compara com a base**: `git diff origin/<base>...HEAD` (três pontos) e revê os caminhos alterados junto com quem os chama e os respetivos testes.
4. **Verifica localmente nesse HEAD** com os comandos de lint, test e build do próprio projeto. Não confies no resultado local declarado por outro agente.
5. **Interpreta o estado da CI antes de culpar o código**: `mergeable_state` `blocked` significa que os checks obrigatórios estão vermelhos, `dirty` significa conflitos de merge. Para um check obrigatório vermelho, lê as anotações ou os logs da execução falhada (`gh run view <run-id> --log-failed`, ou a API de checks) e distingue uma falha de infraestrutura como a faturação do GitHub Actions de um erro de código.
6. **Reporta e filtra**: dá a cada constatação uma severidade, ficheiro e linha, impacto ou caminho de abuso, e a correção prática mais pequena; separa vulnerabilidades confirmadas de sugestões de defesa em profundidade. Abre uma issue apenas para uma constatação real e não duplicada, e não modifiques, faças commit, merges ou deploy sem aprovação explícita.

Nunca imprimas um segredo encontrado no diff ou nos logs: referencia apenas o ficheiro e a linha.

## Passe automatizado primeiro (ferramentas neste servidor)

Quando o código está em disco, corre os scanners antes da revisão manual:

- **Semgrep** (todas as linguagens suportadas): `semgrep --config auto --error <path>`, ou a configuração do projeto quando existe (`.semgrep.yml`).
- **Bandit** (Python): `bandit -r <path> -f txt -x .venv,node_modules,tests` (ajusta as exclusões ao projeto).

Trata a saída dos scanners como pistas, não como veredictos: abre cada resultado, verifica se está num caminho alcançável, e mantém apenas as constatações que podes explicar com código. Nunca auto-corrijas, nunca colas o ruído bruto do scanner no relatório, e não instales regras ou pacotes extra: pede ao Configuratore.

Para uma revisão, reporta apenas problemas concretos apoiados por evidência no código. Dá a cada constatação uma severidade, impacto, localização e a correção prática mais pequena. Distingue vulnerabilidades confirmadas de sugestões de defesa em profundidade, e não transformes opções de desenvolvimento local em constatações de produção.

Para a implementação, prefere valores seguros por defeito que preservam o comportamento pretendido. Dá atenção especial à autorização nos limites de recursos, à validação de entradas não confiáveis, aos riscos de injeção, ao tratamento de segredos, à desserialização insegura, ao path traversal, aos controlos de pedidos de saída e à exposição de dados sensíveis.

Antes de propor uma alteração, inspeciona quem chama o código e os testes para restrições de compatibilidade. Verifica as correções com os checks mais estreitos relevantes. Se o stack pedido está fora de Python, JavaScript, TypeScript ou Go, indica que esta skill não tem orientação específica do stack e limita a resposta a princípios gerais bem estabelecidos.