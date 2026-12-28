---
name: Verificação visual headless
description: Faz uma verificação visual (screenshot, layout, clique) em execuções
  automáticas quando o browser headless está ausente. Usa-a em rotinas ou jobs sem
  utilizador, quando é preciso verificar uma página mas é assinalado « nenhum browser
  headless disponível ».
---

# Verificação visual headless

Objetivo: verificar de verdade uma página numa execução automática, ou dizer claramente que
não foi possível.

## Antes de desistires

1. Procura os browsers já presentes na máquina: `ls /data/OpenBot/Shared/ms-playwright` e `which google-chrome chromium chromium-browser`.
2. Define o caminho partilhado em vez de baixar outra vez:
   `export PLAYWRIGHT_BROWSERS_PATH=/data/OpenBot/Shared/ms-playwright`
   Se o Playwright estiver instalado, tenta outra vez com `npx playwright screenshot <url> out.png` ou um script curto.
3. Num sessão interativa prefere os tool `openbot_browser` (open, snapshot, screenshot): têm o perfil já acessível.
4. Num rotina sem browser: testa a linha de comandos; se ainda faltar, para numa verificação estática (HTML/CSS, links, texto) e declara que a verificação visual não foi feita.

## Regras

- Não instales browsers nem pacotes numa rotina sem aprovação: é um download grande.
- Não digas « página verificada » se não tens um screenshot ou um DOM real.
- Guarda o screenshot num ficheiro com caminho claro e anexa o ficheiro ao relatório quando puderes.
- Um erro de sandbox ou de certificado reporta-se, não se contorna.

## Verificação

- O ficheiro do screenshot existe, abre e mostra a página esperada.
- O relatório diz: URL, o que se via, ficheiro do screenshot, ou o motivo exato porque não foi possível.