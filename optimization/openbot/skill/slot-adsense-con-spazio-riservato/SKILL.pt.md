---
name: Slots AdSense com espaço reservado
description: Integra unidades AdSense manuais num site estático/Astro com
  consentimento, espaço reservado anti-CLS e posições não intrusivas. Usa-a quando
  adicionas ou moves slots de anúncios, quando um anúncio causa layout shift ou quando
  precisas de verificar ads.txt, CTA e consentimento.
example-prompt: Adiciona os slots AdSense aos cartões de oferta e às listas, sem anúncios perto do CTA e sem saltos de página.
---

# Slots AdSense com espaço reservado

Objetivo: inserir anúncios manuais que não movam o layout, não comecem antes do
consentimento e não incomodem a chamada à ação principal.

## Antes de escrever código

1. Reúne os IDs `data-ad-slot` das unidades (são públicos, não são segredos) e as
   posições decididas. Se faltarem, pede-os uma única vez ao utilizador.
2. Escolhe posições pouco intrusivas: nunca acima da dobra, nunca adjacentes ou acima
   do CTA primário, nunca dentro de um bloco legal ou de um formulário.
3. Verifica que `ads.txt` exista com a linha do publisher e que a CSP permita as
   origens AdSense.

## Implementação

- Cria um componente reutilizável que renderize apenas:
  `<ins class="adsbygoogle" data-ad-client=... data-ad-slot=... data-ad-format="auto" data-full-width-responsive="true">`.
  Não repitas o script AdSense em cada componente: carrega-o uma vez a partir do layout.
- Carrega o script apenas depois do consentimento e preenche os slots com
  `(adsbygoogle = window.adsbygoogle || []).push({})` uma única vez por `<ins>`
  (verifica `data-adsbygoogle-status` antes de fazer push).
- Esconde os slots enquanto não houver consentimento (p. ex. uma classe em `<html>`),
  para não deixar boxes vazios a quem recusou. Se o consentimento for revogado, remove a
  tag e volta a esconder os slots.
- Reserva o espaço com CSS (`min-height` realista para o formato, p. ex. 280px desktop
  e 250px mobile) para evitar o layout shift (CLS).
- Nas listas insere o anúncio depois de N cards (p. ex. na sexta); se a lista for mais
  curta, depois do último card, para que nunca termine fora de lugar. Em páginas muito
  curtas avalia o espaço no fim.

## Verificação

- `lint`, test e `build` verdes.
- Procura os IDs dos slots no output gerado para confirmar que apareçam apenas onde está
  previsto.
- Verifica que nenhum anúncio esteja perto do CTA e que a box reservada não crie saltos
  visíveis.
- Reporta os ficheiros tocados e o resultado; nenhum deploy sem um OK explícito.

## Limites

- Não gestões o consentimento publicitário, que compete à CMP do utilizador.
- Com Auto ads ainda ativo, os anúncios podem aparecer fora dos slots: assinala
  limitá-lo a partir do painel AdSense.