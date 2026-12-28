---
name: Gestão de CAPTCHA com takeover guiado
description: "Gerencia um CAPTCHA sem o contornar: reconhece o bloqueio, pede o takeover humano no navegador persistente, espera o resultado e retoma o fluxo. Use-a quando um formulário, um login ou uma página de concurso mostrar um CAPTCHA que você não consegue completar sozinho."
---

# Gestão de CAPTCHA com takeover guiado

## Resultado

O CAPTCHA é resolvido por uma pessoa, ou o bloqueio é reportado com clareza. Você nunca tenta resolvê-lo ou contorná-lo sozinho.

## Procedimento

1. Reconheça o bloqueio: texto "captcha", "verificação de segurança", "você não é um robô", imagem para selecionar ou widget que não responde.
2. Pare e não recarregue a página repetidamente. Um retry cego consome a sessão e não resolve.
3. No navegador persistente, com `openbot_browser.request_takeover` com reason `captcha`, abra o takeover na página bloqueada.
4. Aguarde o resultado do takeover. Quando ele volta, refaça um snapshot da página e verifique que o CAPTCHA desapareceu.
5. Retome do passo seguinte do fluxo original, sem recomeçar do zero.
6. Se o takeover não estiver disponível ou vier vazio duas vezes, reporte: site, página, tipo de CAPTCHA, o que você tentou e o que é necessário.

## Em uma rotina

Não chame `request_takeover` numa run de rotina. Reporte o bloqueio com site e página e pare por aí.

## Restrições

- Nunca resolver o CAPTCHA com reconhecimento automático, serviços externos ou overlays falsos.
- Nunca declarar um formulário enviado se o CAPTCHA não foi realmente superado.
- Não pedir credenciais no chat.

## Verificação

O fluxo retoma da página desbloqueada e a ação seguinte funciona, ou o bloqueio é reportado com dados verificáveis.
