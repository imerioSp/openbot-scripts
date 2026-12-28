---
name: Merge de PR bloqueadas por billing
description: "Gere as PR bloqueadas apenas pelo limite de gastos ou por pagamentos falhados do GitHub Actions: separa-as dos falhos reais, pede o ok ao utilizador e faz executar o admin merge pelo DevOpsBot, resolvendo os eventuais conflitos seguintes. Usa-a quando os check vermelhos de várias PR dependem da faturação do Actions."
---

# Merge de PR bloqueadas por billing

## Procedimento

1. **Verifica a identidade GitHub** com `get_me` antes de qualquer escrita. Usa o conector GitHub da Composio; passa ao conector MCP só se a Composio não conseguir. Não escrevas se a identidade não for a esperada.

2. **Lista as PR indicadas** e para cada uma lê `mergeable_state`, os check pedidos, as anotações dos job e as review. Se a branch está atrás de `main`, atualiza-a só quando os novos check puderem mesmo arrancar.

3. **Classifica cada check vermelho**:
   - é um bloqueio de billing se as anotações dos job falam de pagamentos falhados ou spending limit, e os job não executam passos reais;
   - é um falho real se houver um test vermelho ou em timeout, um erro de build, lint, tipos ou dependências.
   Se encontrares um falho real, exclui essa PR do merge e atribui o fix ao agente responsável indicando PR, check e ficheiro/linha disponíveis.

4. **Não atribuas fixes de código só por billing.** Reúne as PR bloqueadas apenas por billing, explica ao utilizador que é preciso desbloquear Billing & plans do GitHub e pede o ok explícito para o admin merge. Sem ok explícito não procedas.

5. **Com o ok do utilizador, encarrega o DevOpsBot** de fazer o admin merge das únicas PR indicadas como bloqueadas por billing. Especifica que a autorização cobre os check vermelhos devidos ao billing, que não deve fazer force push e que deve restaurar as proteções da branch depois dos merge. Nota operativa: `gh pr merge --admin` sozinho não salta os check obrigatórios se `enforce_admins` estiver ativo; a que funciona é ler a proteção, guardar o valor ORIGINAL de `enforce_admins`, desativá-lo, fazer o merge via API REST (`merge_method: merge`), depois pôr o valor original de volta e verificá-lo.

6. **Verifica os resultados.** Se um merge gera conflitos, resolve-os guardando a versão mais completa do documento ou o superset dos dados; verifica coerência de contadores, chaves únicas, formatos e URL; faz push não-force e repete o merge.

7. **Reporta por cada PR**: número, resultado (merged, bloqueada, em espera), SHA de merge se mergida, motivo do bloqueio se bloqueada. Se nada mudou, não envies mensagens.

## Regras e armadilhas

- Verifica sempre a identidade antes de uma escrita: evitas merge atribuídos ao utilizador errado.
- Não trates o billing como um bug de código: atribuirias trabalho inútil aos agentes de desenvolvimento.
- Exclui sempre as PR com falhos reais: um admin merge não deve esconder test ou build rotos.
- Não faças admin merge sem ok explícito do utilizador: é uma ação que salta os check.
- Não faças force push e não modifiques código fora dos conflitos: o perímetro continua merge e resolução de conflitos.
- Antes de desativar `enforce_admins` guarda o valor original: alguns repo já o têm desativado, e reativá-lo «por segurança» mudaria a configuração. Depois do merge restaura o valor original e verifica-o.
- Na resolução dos conflitos não escolhes uma parte às cegas: compara conteúdo, completude e dados, e conserva o superset.

## Formato do resultado

Responde em italiano, breve e seco, com uma tabela ou lista por PR. Inclui sempre número de PR, resultado, SHA de merge e motivo do bloqueio. Acrescenta uma linha final só para o que ainda exige uma ação do utilizador.

## Verificação final

Antes de fechar verifica que: cada PR indicada esteja mergida com SHA ou bloqueada com motivo; nenhuma PR com falho real tenha sido mergida; não tenha sido feito nenhum force push; nenhuma modificação tenha ocorrido fora dos ficheiros em conflito; as proteções da branch tenham voltado ao estado original (mesmo valor de `enforce_admins` de antes).