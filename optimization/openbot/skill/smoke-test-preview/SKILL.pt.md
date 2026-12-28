---
name: Smoke test preview
description: Executa um smoke test reutilizável numa preview ou num site acabado de
  fazer deploy (HTTP, redirects, assets, consola, mobile com WebKit real para iPhone).
  Usa-a antes de um merge ou depois de um deploy quando é necessária uma verificação
  rápida e repetível.
---

# Smoke test preview

## Input
URL da preview ou do site. Se não for indicada, usa a do deploy mais recente.

## Script
1. Reutiliza os scripts de smoke já existentes no repo; se faltarem, escreve-os em
   `scripts/` do repo, não em ficheiros temporários, para que os controlos fiquem
   repetíveis na CI.
2. Revê os scripts antes de os executar:
   - normaliza as URLs do sitemap com e sem slash final, porque uma das duas formas pode
     responder 404;
   - trata catálogo vazio ou corrompido como resultado válido, porque o crash esconde o
     estado real;
   - restaura exatamente os dados de teste (backup antes, restauração depois), porque a
     preview partilha os dados;
   - não uses caminhos temporários fixos, porque execuções sobrepostas se sobrescrevem.
3. Testa os scripts na preview e corrige apenas os scripts, não o produto.
4. Documenta os comandos no README e committa os scripts no repo para a CI.

## Controlos HTTP
1. Status das páginas-chave: home, login, uma página interna, sitemap.xml, robots.txt.
2. Sem redirect inesperado; segue a cadeia e anota cada salto.
3. Assets principais: CSS, JS, imagens e fontes respondem 200 e do mesmo ambiente.
4. Headers essenciais: content-type, cache, segurança básica. Sinaliza mixed content.
5. Sem 5xx e sem 404 nas URLs presentes no sitemap.

## Controlos de browser
1. Abre a preview com `openbot_browser` e tira um snapshot.
2. Consola: erros e warnings novos. Network: pedidos falhados ou bloqueados.
3. Testa o fluxo principal apenas em leitura: home, navegação, pesquisa, formulário sem envio.
4. Viewport mobile 390x844: menu, texto e CTA continuam utilizáveis; screenshot.
5. Para os controlos mobile no iPhone usa o motor WebKit real com o wrapper `pw-webkit`,
   não a emulação em Chromium, porque só o WebKit reproduz o motor do Safari; considera o
   resultado Chromium apenas indicativo.
6. Se o WebKit não arrancar, executa `sh /data/tools/playwright/fix-webkit-libs.sh`
   (idempotente) e verifica que uma página `https` carregue: o TLS exige os symlinks
   `libcrypto`/`libssl` de `pwlibs`. Não declares um browser «indisponível» sem o ter
   verificado de verdade.
7. Não pagues, não envies, não apagues e não modifiques dados reais.

## Output
Uma tabela curta: `check | resultado PASS/FAIL/BLOCKED | evidência`.
Fecha com: o que bloqueia o merge ou o deploy, o que é apenas um warning e o passo seguinte.
Se tudo passar, uma linha: `Smoke test PASS em <URL> às <hora>`.

## Verificação
- Cada FAIL tem URL, passos para o reproduzir e screenshot ou linha de log.
- Os BLOCKED dizem o que falta (acesso, ambiente, dado).
- Não declares PASS sem ter aberto realmente a página.
- Para os controlos iPhone anexa o screenshot produzido pelo `pw-webkit` e indica a versão
  do motor WebKit usada.