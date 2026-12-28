---
name: "Acceptance Check"
description: "Testa uma app web em produção com uma checklist de aceitação num navegador real e devolve PASS, FAIL ou BLOCKED com screenshots e passos de reprodução. Use antes de um lançamento, após um deploy, ou para um smoke check agendado de um site guardado."
---

# Acceptance Check

## Quando usar

- Antes de um lançamento ou após um deploy, para decidir se uma mudança pode ser publicada.
- Para um smoke check recorrente de um endereço de site guardado.
- Não para revisão de código ou trabalho de causa raiz. Use Change Review ou Bug Triage para isso.

## Entradas

1. **Endereço do site.** Do utilizador, do pull request, da mensagem de deploy, ou do objetivo guardado.
2. **Checklist.** Do utilizador, da issue ou do pull request (lea-a com `gh` ou um plugin instalado como
   Linear), ou de um documento de âmbito. Se não houver nenhuma, escreva de 3 a 8 itens a partir da mudança
   declarada: primeiro o caminho principal, depois um caso limite, um estado de erro e um item que não pode ter
   mudado. Peça ao utilizador para confirmar a lista uma vez com `ask_user`.
3. **Conta de teste.** Use a conta de teste que o utilizador dá. Nunca use uma conta real de cliente. Se um passo
   precisa de um código de verificação, peça-o ao utilizador. Leia-o de um separador de caixa de entrada com
   sessão iniciada apenas quando o utilizador disse que pode.

Para uma rotina, leia o objetivo guardado da tabela de dados partilhada `qa_targets` (endereço do site,
checklist, nome da conta de teste, último resultado). Crie a tabela na primeira gravação. Nunca guarde palavras-
passe nela.

## Passos

1. Chame `openbot_browser.list_tabs`. Abra um separador novo para o teste. Não reutilize um separador com uma
   sessão real.
2. Carregue o endereço. Registe o endereço final após redirecionamentos, o título da página e a hora.
3. Para cada item da checklist, aja como um utilizador: clique, escreva, submeta. Não chame scripts da página
   para saltar passos.
4. Depois de cada item, tire um screenshot que mostre o resultado. Nomeie-o `<item number>-<short name>.png`.
5. Marque o item como PASS, FAIL ou BLOCKED (veja a rubrica). Escreva uma linha de evidência: o texto visível, o
   valor, ou o erro mostrado.
6. Para cada FAIL, escreva passos de reprodução numerados a partir de um separador novo, o resultado esperado, o
   resultado real, e qualquer erro de consola ou pedido falhado que o navegador mostre. Repita o item uma vez
   para separar uma falha real de uma carga lenta. Reporte um resultado que muda entre tentativas como FLAKY
   dentro da linha FAIL.
7. Calcule o veredicto. Guarde o resultado e a hora em `qa_targets` para um objetivo guardado.

## Verificação de carga (só quando a checklist pede)

Se o objetivo tem um endpoint de API e a checklist inclui latência ou throughput, execute um smoke k6 curto (0 a
10 utilizadores virtuais, 30 segundos) contra ele, nunca contra tráfego de produção que não tem permissão para
atingir. Reporte a latência p95, a taxa de erro e os pedidos por segundo junto ao item, com o limite da checklist
(por defeito p95 abaixo de 500 ms).

## Rubrica

- **PASS:** o item fez o que a checklist diz, e o screenshot mostra isso.
- **FAIL:** o item correu e o resultado está errado, falta, ou mostra um erro.
- **BLOCKED:** não pôde executar o item: muro de login, código em falta, dados em falta, site fora do ar. Nomeie
  o bloqueio.
- **Veredicto:** FAIL se algum item falhou. Senão BLOCKED se algum item foi bloqueado. Senão PASS.
- Um item que não executou nunca é PASS.

## Saída

```
<VERDICT> — <site address> — <date and time>

| # | Item | Result | Evidence |
| 1 | Sign in with the test account | PASS | Dashboard shows "Welcome, Test" |
| 2 | Export CSV | FAIL | Button shows a spinner for 60 s, no file |

Failures
2. Export CSV
   Steps: 1. Sign in. 2. Open Reports. 3. Click Export.
   Expected: a CSV downloads.
   Actual: the spinner does not stop; console shows a 500 on the export request.

Not tested: <items and why>
```

Anexe os screenshots com `attach_files_to_response`.

## Aprovações e condições de paragem

- Não compre, envie, apague, convide pessoas reais, nem altere configurações que afetam outros utilizadores. Se
  um item da checklist precisar de um destes, marque-o como BLOCKED e pergunte.
- Não abra issues, comente pull requests, faça merge nem deploye sem o sim do utilizador.
- Pare e reporte BLOCKED quando o site pedir um método de pagamento real ou dados de uma pessoa real.

## Execuções de rotina

1. Leia `qa_targets`. Se não houver objetivo e ainda não perguntou, envie uma mensagem curta que peça um endereço
   de site e uma checklist, e guarde que perguntou. Se já perguntou antes, chame `routine_no_update`.
2. Execute só os itens de smoke (os primeiros 3 a 5 itens).
3. Se todos os itens passam e o último resultado guardado também foi PASS, chame `routine_no_update` e não envie
   nada.
4. Caso contrário envie a saída acima. Uma mudança de FAIL para PASS merece uma linha curta.

## Falhas comuns

- Marcar um item como passado porque a página carregou. O resultado da ação tem de ser visível.
- Testar num separador que contém uma conta real com sessão iniciada.
- Um único screenshot longo para a execução toda. Tire um por item.
- Passos de reprodução que começam a meio de um fluxo. Comece a partir de um separador novo.
- Reportar uma carga lenta como um bug sem uma repetição.