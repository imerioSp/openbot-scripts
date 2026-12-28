---
name: notion-reordinamento
description: "Workflow para reordenar e organizar páginas e bases de dados no Notion: inventário, diagnósticos, backup antes da reordenação, criação de hub e subpáginas, renomeação com update_properties, atualização dos índices. Usa-o quando o utilizador quiser limpar/reordenar um workspace Notion ou quando aparecer desperdício de estrutura (páginas duplicadas, demasiado longas, órfãs)."
---

# Reordenação Notion

## Objetivo
Tornar legível um workspace Notion sem perder nem duplicar conteúdo, ficando dentro da lista de permissões concedidas pelo utilizador. A reordenação deve ser sempre reversível ou, em qualquer caso, protegível com um backup.

## Workflow

1. **Inventário**
   - Pesquisa páginas e bases: `notion-search` com queries genéricas (`progetto`, `app`, `bot`, `analisi`, etc.).
   - Faz fetch de cada página uma só vez e guarda título, secções e comprimento (contar palavras).
   - Não abras a mesma página mais do que uma vez.
   - Classifica: base, páginas top-level, subpáginas.

2. **Diagnóstico**
   - Duplicados ou conteúdo sobreponível (ex. página principal com análise superada + histórico separado).
   - Grupos semelhantes a juntar sob um hub.
   - Páginas demasiado longas: limiar ~8-10 secções ou ~1500 palavras.
   - Páginas órfãs sem ligações.

3. **Backup antes da reordenação**
   - Antes de cada «spoke» (fragmentação ou reorganização), cria uma subpágina `Backup pre-riordino` com o conteúdo original completo.
   - Copia o conteúdo limpo: o `text` do fetch inclui um wrapper `<page ...>...</page>`; remove o wrapper, `<properties>`, `<iconMetadata>`, `<ancestor-path>` antes de guardar.

4. **Criar hub e subpáginas**
   - Hub: secções fixas Objetivo, Estado, Decisões, Índice, Links.
   - Índice: links para as subpáginas (menções nativas do Notion, não markdown bruto).
   - Subpáginas: conteúdo das secções correspondentes + secção «Documentos ligados» que aponta para o hub.
   - Não apagues nada: a página original fica como «original» ou como backup.

5. **Renomear**
   - Usa `notion-update-page` com `command: "update_properties"` e `properties: { title: "Nuovo titolo" }`.
   - Não uses `replace_content` com `allow_deleting_content: true` (apaga conteúdo).
   - A renomeação é reversível (põe-se o título velho de volta).

6. **Atualizar índices**
   - As menções nativas do Notion resolvem automaticamente o título atualizado: verifica antes de fazer update_content.
   - Se o texto visível do link for velho, usa `update_content` com `old_str`/`new_str` mínimos que façam match uma única vez.
   - Nunca `replace_content` sem confirmação.

## Restrições comuns
- Nunca apagar, juntar ou arquivar sem ok explícito do utilizador.
- Não tocar bases sem necessidade e sem ok.
- Nenhuma despesa, nenhum envio, nenhuma alteração em Linear/GitHub sem permissão.
- Se uma operação exige `allow_deleting_content: true`, salta-a e assinala-a no relatório.
- Limite: não passar do perímetro do utilizador.

## Verificação
- Volta a fazer fetch das páginas modificadas e confirma título, conteúdo e links.
- Compara backup e conteúdo antes/depois.
- Reporta: páginas criadas/modificadas (título + URL), saltadas com motivo, pontos que exigem ok.