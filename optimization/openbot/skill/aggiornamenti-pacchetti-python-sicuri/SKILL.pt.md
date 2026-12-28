---
name: Atualizações de pacotes Python seguras
description: "Atualize com segurança os pacotes Python compartilhados: mapeie as
  restrições a montante, atualize apenas se continuarem compatíveis, restaure
  imediatamente em caso de quebra e feche com import e pip check limpos. Se um
  pacote aparecer instalado mas incompleto, reinstale junto o pacote complementar
  que contém os arquivos. Use-a quando o usuário aprovar a atualização ou o
  reparo de pacotes Python instalados."
---

# Atualizações de pacotes Python seguras

## Procedimento

1. **Delimite o perímetro.** Verifique o ambiente em uso (`python3 -m pip --version`, `python3 -c "import sys; print(sys.prefix)"`) e mantenha a lista de pacotes aprovados pelo usuário. Trabalhe no ambiente do usuário ou no virtualenv da aplicação.
   - Nunca `sudo` nem pacotes de sistema, salvo pedido explícito.
   - Um pacote por vez: assim você sabe qual causou um problema.

2. **Fotografe o estado atual.** Salve o freeze em uma pasta temporária aprovada: `python3 -m pip freeze > /tmp/opencode/pip-freeze-$(date +%F-%H%M).txt`. Para cada candidato execute `python3 -m pip show <pkg>` e anote versão, `Requires` e `Required-by`.
   - A versão exata anotada é o ponto de restauração: sem ela, o rollback é uma adivinhação.

3. **Mapeie as restrições.** Execute `python3 -m pip check` para ver os conflitos já presentes. Para cada candidato leia os pacotes que o requerem e seus limites: `python3 -c "from importlib.metadata import requires; print(requires('<pkg>'))"` sobre os dependentes.
   - Se um dependente fixa um limite superior incompatível, não atualize: sinalize o bloqueio e aguarde.

4. **Teste a seco.** Execute `python3 -m pip install --dry-run --upgrade --upgrade-strategy only-if-needed <pkg>` e leia a lista de pacotes e versões que seriam tocados, incluindo os arrastados.
   - Se o dry-run tocasse também pacotes não aprovados, pare e peça confirmação.
   - Antes de atualizar uma biblioteca usada por uma aplicação, verifique os imports do seu código (ex. `Icon` de `mcp.types`): se o código usa a API da versão instalada, não a atualize e declare que ela permanece nessa versão.

5. **Atualize.** Execute `python3 -m pip install --upgrade --upgrade-strategy only-if-needed <pkg>`, depois de explicar em uma linha o que está prestes a mudar.

6. **Verifique após cada atualização.**
   - `python3 -m pip check`
   - importe cada módulo a jusante listado em `Required-by`: `python3 -c "import <modulo>; print(<modulo>.__version__)"`
   - execute um teste mínimo da função que usa o pacote (um comando curto da aplicação ou um script de poucos segundos)
   - se a aplicação estiver rodando, verifique os logs para novos tracebacks
   - Não passe para o pacote seguinte enquanto essas verificações não passarem.

7. **Repare instalações incompletas.** Se um pacote parece instalado mas faltam arquivos (ex. `fastmcp` sem `fastmcp/__init__.py`), identifique o pacote complementar que os contém (ex. `fastmcp-slim`) e reinstale ambos com `uv` no mesmo ambiente.
   - Os imports que passam não bastam: após o reparo, repita o lançamento real do app ou do servidor e o teste completo, e depois verifique a versão resultante dos pacotes envolvidos.

8. **Restaure no primeiro erro.** Se imports, testes ou `pip check` falharem, reinstale imediatamente a versão anterior: `python3 -m pip install '<pkg>==<versão-anterior>'`, e repita as verificações do passo 6.
   - Não deixe o ambiente quebrado para « ver se conserta sozinho ».
   - Se a restauração não bastar, reinstale os pacotes tocados pelo freeze salvo e sinalize o ocorrido.

9. **Feche com a verificação global.** `python3 -m pip check` deve estar limpo, todos os módulos principais devem importar e, se existir um comando de lançamento, execute-o por alguns segundos. Elimine os arquivos temporários criados, conservando o freeze se ele puder servir.

## Como entregar o resultado
- Tabela curta: pacote, versão anterior → nova (ou restaurada), resultado.
- Uma linha para cada pacote bloqueado, com o motivo (ex. « requer < X ») e quando poderá ser atualizado.
- Conclua com o resultado final: `pip check` limpo e módulos importados sem erros.

## Regras
- Nunca mostre chaves ou segredos, mesmo quando os pacotes dizem respeito a provedores.
- Não desinstale nem remova ambientes para resolver um conflito: atualize, reinstale ou restaure.
- Um salto de versão maior é uma mudança separada: peça aprovação antes de aplicá-la.
