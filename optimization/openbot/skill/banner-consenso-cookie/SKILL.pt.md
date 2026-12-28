---
name: Banner de consentimento de cookies
description: Adiciona ou revê um banner de consentimento de cookies reutilizável e conforme, com recusa fácil, categorias granulares e bloqueio dos scripts antes do consentimento. Usa-a quando um projeto web tiver de gerir cookies e tracking.
---

# Banner de consentimento de cookies

## Objetivo
Um consentimento de cookies simples de usar, igual em todos os projetos, que não carregue tracking antes da escolha.

## Requisitos mínimos
- Aceitar e recusar ao mesmo nível visual. Nada de banners que escondam a recusa.
- Categorias separadas: necessários, analíticos, marketing, preferências. Os necessários ficam sempre ativos e explicados.
- Nenhum cookie não necessário antes do consentimento. Bloqueia os scripts, não só o banner.
- Links para a política de privacidade e a cookie policy, e uma forma de reabrir as preferências.
- Consentimento guardado com data e versão, renovado depois de ~6 meses ou quando o texto muda.
- Google Consent Mode v2, se houver produtos Google: `ad_storage`, `ad_user_data`, `ad_personalization`, `analytics_storage` a `denied` por omissão, depois atualizados.
- Texto curto, em italiano claro, com o nome do titular e porque se usam cookies.

## Procedimento
1. Inventário: enumera scripts, cookies e domínios de terceiros já presentes no projeto.
2. Componente interno reutilizável (não um CMP externo, salvo pedido): estado do consentimento, categorias, botões, painel de preferências, função para o reabrir.
3. Carrega cada script só se a sua categoria for consentida. Um único helper `loadIfConsented(category, loader)` evita controlos dispersos.
4. Guarda o consentimento em `localStorage` com chave estável, por exemplo `cookie-consent-v1`.
5. Aplica e verifica em mobile, teclado, screen reader e com JavaScript lento.

## Verificação
- Antes do consentimento: nenhum cookie analítico ou de marketing e nenhuma requisição aos respetivos domínios.
- Recusa: analytics e marketing ficam desligados mesmo após um reload.
- Aceitar só analíticos: os marketing ficam desligados.
- Preferências reabertas e modificadas: o carregamento muda sem reset.
- O banner é acessível e utilizável com teclado e a 390 px de largura.