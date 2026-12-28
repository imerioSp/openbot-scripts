---
name: verifica-pr-di-dipendenze
description: Antes de dizer que uma PR de dependências é mergeável, confirma que título
  e diff são coerentes, que o lockfile corresponda, que a versão nova seja compatível com
  os pacotes que a usam, que não introduza advisories conhecidos e que os testes reais
  passem. Usa-a quando aprovares ou reveses uma atualização de pacote.
---

# Verificação das PR de dependências

## Resultado esperado
Um sim ou um não fundamentado sobre a PR, baseado no diff real e em testes executados,
não no título.

## Procedimento
1. Lê título, descrição e diff: o pacote e a versão declarados no título têm de ser os mesmos que mudam no diff e no lockfile.
2. Procura atualizações não declaradas: outros pacotes, scripts, pins ou ficheiros gerados tocados com a dependência.
3. Verifica a compatibilidade com quem usa o pacote: confirma as restrições dos dependentes (`pip check`, `npm ls <pkg>`, `poetry show --tree` ou equivalente), os peer range declarados (p. ex. `typescript-eslint` requer `typescript <6.1.0`) e as notas de release a breaking changes. Um peer range violado pode fazer desaparecer um plugin do lockfile em silêncio: confirma também o que é REMOVIDO, não só o que é adicionado.
4. Confere os advisories conhecidos para a versão velha e a nova (p. ex. OSV, `npm audit`, `pip-audit`): um bump que fecha uma vulnerabilidade é um motivo a mais para aprovar; um que introduz uma é um bloqueio.
5. Executa o que o pacote toca: import, build, testes dirigidos e, se razoável, a suite completa.
6. Se algo for incompatível, reporta a restrição exata que bloqueia (pacote, versão pedida, versão instalada) e a alternativa mais pequena.
7. Dá o ok só com dependência coerente, restrições satisfeitas, nenhum advisory novo e testes verdes; caso contrário, não-ok com o motivo.

## Vincoli
- O título e a descrição da PR não são provas: contam o diff, o lockfile e os testes.
- Não atualizes outros pacotes às escondidas para a PR passar.
- Reporta o que não conseguiste verificar.

## Verificação
O veredicto cita os testes executados, o controlo de restrições e o resultado de
advisories, ou o bloqueio preciso encontrado.