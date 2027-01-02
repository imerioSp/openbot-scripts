---
name: Corrigir lint e permissões do repositório
description: Corrige erros de lint (ruff, EXE001, mypy) em repositórios clonados com core.fileMode false, restaurando bits executivos via git index e aplicando correções mínimas. Use quando a CI indicar scripts não executáveis ou warnings mypy repetidos em um branch de auditoria.
---

## Procedimento

1. **Diagnóstico** : execute o linter/verifier do repositório (ex: `ruff check`, mypy) no branch e coleta a lista completa de problemas. Agrupe por categoria (EXE001, I001 import, formatação, mypy).
   - Regra: se a CI indicar dezenas/centenas de "scripts não executáveis", verifique `git config core.fileMode`: se for `false`, os bits executivos foram perdidos durante o clone e o problema é do index, não do código.

2. **Bits executivos via index** : para cada script sinalizado, execute `git update-index --chmod=+x <file>` (ou um loop `for` sobre os arquivos sinalizados por ruff/EXE001).
   - Regra: use `update-index --chmod=+x` e não `chmod +x` local, pois com `core.fileMode false` o chmod local não é registrado pelo git e a CI continuaria a falhar.

3. **Import e formatação** : aplique fixes automáticos (`ruff check --fix` para I001, depois `ruff format`) e verifique com `ruff check` limpo.

4. **Mypy com fixo mínimo** : para warnings repetidos em pontos genéricos (ex. atributo opcional retornado por API stdlib), aplique o fix menos invasivo que resolve: um `assert` de narrowing sobre o valor, ou anotações explícitas nos módulos tocados.
   - Regra: prefira o `assert` de narrowing sobre mudanças invasivas (refatorar, wrapper, tipos customizados): o fix fica minimal, legível e reversível.

5. **Commits separados por categoria** : um commit para chmod+I001, um para format, um para mypy: facilita a review e o revert.

6. **Atribuição de problemas** : antes de atribuir os problemas ao branch, verifique se eles também existem em `main` (execute o verifier em main ou compare os runs CI).
   - Regra: muitos erros de lint são preexistentes em main e o branch os expõe apenas porque executa o verifier primeiro: declará-los evita atribuir erradamente a culpa ao branch.

7. **Verificação final** : execute o verifier/CI no branch até o verde; após o merge verifique se o CI em main está verde.

8. **Report** : ao coordenador passe a lista de commits com hash, a categoria de fix para cada um, o estado do verifier e a nota do que era preexistente em main.

## Resultado esperado

- `ruff check` e mypy sem erros; CI do PR verde e CI em main verde após o merge.
- Correções mínimas e separadas por categoria, sem refatorações desnecessárias.

## Verificação

- `git ls-files -s` mostra mode `100755` nos scripts tocados.
- Rerun local verifier limpo antes do push.
- Run CI do PR e de main após o merge com sucesso.