---
name: cv-editing-in-canva
description: "Modifica um CV existente no Canva: lê o design, corrige texto e layout via
  conector, alinha os blocos e o mantém em uma única página. Use quando o CV vive no Canva e
  precisa ser melhorado ou adaptado, sem nunca inventar fatos."
---

# Procedimento

1. **Leia o design.** Obtenha o ID do design do link e abra o conector do Canva em modo somente leitura. Extraia texto, ordem das seções e medidas de cada elemento (left, top, width, height, font, fontSize, lineHeight, cor, align).
   - Regra: trabalhe primeiro sobre uma leitura completa, porque com colunas o texto volta fora de ordem e você corrigiria a sequência errada.

2. **Analise.** Compare estrutura, cargos, datas, erros de digitação, coerência dos títulos e impacto das experiências. Marque o que falta (números, idiomas, certificações, datas dos cargos individuais) e pergunte com uma pergunta curta.
   - Regra: nunca invente fatos, datas, empresas ou títulos, porque o CV deve permanecer verdadeiro.

3. **Prepare a versão ATS separada.** Gere um arquivo de coluna única, sem foto, com seções padrão e datas uniformes (docx + pdf).
   - Regra: mantenha sempre este arquivo distinto do design do Canva, porque um layout de duas colunas com foto não é legível pelos ATS.

4. **Aplique as correções ao design via conector.** Corrija erros de digitação, uniformize as datas, reduza os dados pessoais ao essencial (cidade, telefone com prefixo), traduza os títulos de seção, ajuste os nomes dos cargos. Use os IDs dos elementos lidos no passo 1.
   - Regra: não toque em elementos fora da área da mudança, porque qualquer deslocamento lateral quebra a paginação existente.

5. **Alinhe cada bloco novo à coluna.** Reutilize a mesma caixa de texto da coluna (mesmo left e width) com `textAlign: end`, para que a borda direita coincida com as datas e os nomes das empresas.
   - Regra: não deixe texto alinhado à esquerda numa coluna alinhada à direita, porque aparece desalinhado mesmo estando no lugar certo.

6. **Defina a fonte e a hierarquia.** Título em linha separada, maiúsculas, negrito, menor que as entradas; entradas em regular; corpo não abaixo de 12–13 px; lineHeight ~1,4; cor consistente (cinza para texto secundário).
   - Regra: não desça de 9 pt para caber o bloco, porque o texto se torna ilegível: melhor reestruturar ou encurtar.

7. **Mude a família da fonte manualmente.** O conector de edição não muda a família: abra o editor do Canva, selecione os elementos e aplique a mesma tipografia do resto do CV.
   - Regra: não salve ainda: passe primeiro pela verificação do passo 9.

8. **Espacie verticalmente.** Coloque o bloco novo a 5–10 px do elemento anterior.
   - Regra: não o deixe dentro do espaçamento de uma entrada sem declarar, porque parece pertencer àquela experiência.

9. **Verificação sistemática na prévia, antes de salvar.** Renderize a prévia atualizada do design e confira, elemento por elemento, comparando as medidas (left, top, width, height) e não apenas a aparência visual:
   - **Sobreposições:** nenhum par de caixas se intersecta, nem entre textos nem entre texto e linhas divisórias ou ícones.
   - **Textos que transbordam:** cada caixa fica dentro da sua coluna e não ultrapassa a margem nem o bloco seguinte; se uma linha quebrar, recalcule a altura esperada e reposicione em consequência.
   - **Alinhamento entre blocos:** os elementos da mesma coluna compartilham a mesma borda (direita ou esquerda) e o espaçamento vertical é consistente (5–10 px).
   - **Página única, hierarquia e legibilidade:** página única, título mais pesado que as entradas, corpo legível.
   - Regra: corrija as medidas, renderize de novo e repita a verificação até a prévia estar limpa; um deslocamento pode criar outro, então não pare na primeira passada.
   - Regra: se o conector não oferece a prévia, use o screenshot do editor ou exporte uma preview: não salve às cegas.

10. **Mantenha uma única página.** Confira o número de páginas no design e exclua as vazias antes do export.
    - Regra: exclua sempre as páginas vazias antes de exportar, porque o PDF sairia em várias páginas mesmo sem conteúdo.

11. **Salve e confirme.** Salve o design somente após a verificação do passo 9 e verifique que o Canva confirme o salvamento.
    - Regra: alterações não salvas se perdem ao fechar, então uma prévia limpa não vale se não foi salva.

12. **Para a revisão gráfica, delegue.** Passe a um agente gráfico as medidas exatas dos elementos (posição, caixa, fonte, corpo, cor) e as prévias, pedindo a causa do problema e as correções por prioridade.
    - Regra: passe números medidos, não impressões, porque uma revisão sem medidas leva a correções aleatórias.

# Resultado esperado

- CV melhorado, com as mudanças explicadas uma a uma e uma breve lista dos pontos fracos restantes.
- Design do Canva atualizado e salvo, em uma única página, mais o arquivo ATS separado.
- Linguagem direta e concreta: cada crítica vem com a correção proposta.
- Não envie o CV a terceiros, não candidate-se, não publique nada sem um ok explícito; não prometa entrevistas.

# Verificação final

- Prévia conferida e limpa (sem sobreposições, sem textos transbordando, blocos alinhados) antes do salvamento final.
- Página única, nenhum elemento fora da coluna ou sobreposto.
- Borda direita alinhada, hierarquia visível, corpo legível, mesma tipografia do resto do CV.
- Nenhum fato adicionado que já não estivesse no CV original.
