---
name: dominio-cloudflare-pages
description: Conecta um domínio a um site no Cloudflare Pages ou Workers (DNS no Cloudflare, redirecionamento www, TLS/SSL) e verifica se tudo funciona. Use-a quando um domínio for configurado ou migrado para a Cloudflare, quando o TLS ou os redirecionamentos darem problemas, ou antes de declarar um site online.
---

# Domínio Cloudflare + Pages

## Objetivo
Um domínio que abre o site na Cloudflare, com DNS correto, apenas um host canônico (apex ou www), HTTPS forçado e TLS estrito, comprovado com comandos reais.

## Antes de tocar em nada
1. Pergunte (ou descubra a partir dos dados já fornecidos): o domínio, onde está registrado (registrar), onde estão os DNS agora, e qual é o site de destino (projeto Pages ou Worker).
2. Verifique o estado real, não o contado:
   - `dig +short NS esempio.com` (quem gerencia os DNS agora)
   - `dig +short A esempio.com` e `dig +short CNAME www.esempio.com`
   - `curl -sI https://esempio.com | head -5`
3. Não altere os DNS de um domínio que o usuário não nomeou. Não mexa nos registros MX/email (email recebendo) sem pedir.
4. Se um registro for ambíguo ou já houver outro serviço (email, outro site), pergunte antes de sobrescrever.

## Procedimento
1. **Adicione o site na Cloudflare**: dashboard → Add a site → domínio → plano Free. A Cloudflare mostra dois nameservers (`xxx.ns.cloudflare.com`, `yyy.ns.cloudflare.com`).
2. **Troque os nameservers no registrar** (IONOS, GoDaddy etc.): substitua os atuais pelos dois da Cloudflare. A propagação pode levar de poucos minutos a 24 horas; verifique com `dig +short NS ejemplo.com` até os da Cloudflare aparecerem. A partir desse momento os registros são geridos só na Cloudflare, não no registrar.
3. **Crie os registros DNS** na Cloudflare:
   - Projeto Pages: `CNAME @ → <progetto>.pages.dev` (o apex usa o CNAME flattening, então serve) e `CNAME www → <progetto>.pages.dev`, ambos proxied (nuvem laranja).
   - Worker com domínio personalizado: adicione o domínio nas configurações do Worker e deixe que ele crie os registros.
   - Se o hosting der endereços IP fixos, use registros `A`/`AAAA` em vez do CNAME.
   - Sem duplicar: um único registro por nome de host.
4. **Escolha o host canônico** (apex ou www) e redirecione o outro com uma regra Redirect 301:
   - Rules → Redirect Rules: de `www.esempio.com/*` para `https://esempio.com/$1` (ou o contrário), 301 permanente.
   - Mantenha o registro DNS do www (proxied), senão o redirecionamento não começa.
5. **Garanta o TLS** em SSL/TLS:
   - Encryption mode: **Full (strict)** (não Flexible: causa loops de redirecionamento).
   - Always Use HTTPS: **on**.
   - Minimum TLS: **1.2** (1.3 se o site não usa clientes antigos).
   - Automatic HTTPS Rewrites: on.
   - HSTS só se o site estiver pronto (difícil de reverter).
6. **Verifique com evidências** antes de dizer "online":
   - `dig +short NS ejemplo.com` → nameservers da Cloudflare
   - `curl -sI http://esempio.com | head -3` → 301 para https
   - `curl -sI https://esempio.com | head -5` → 200 e headers da Cloudflare
   - `curl -sI https://www.esempio.com | head -3` → 301 para o host canônico
   - `openssl s_client -connect esempio.com:443 -servername esempio.com </dev/null 2>/dev/null | openssl x509 -noout -dates -subject` → certificado válido
   - Abra a página e verifique que não haja conteúdo misto (imagens/scripts http).
7. **Reporte**: domínio, nameservers, registros criados, host canônico, modo TLS, resultado dos comandos. Se algo não estiver verificado, diga.

## Erros típicos e causa
- **NXDOMAIN / site não encontrado**: nameservers ainda não propagados ou registro faltando.
- **522 / 521**: a Cloudflare alcança o hosting mas a origem não responde: verifique o projeto Pages ou o IP.
- **525 / 526**: certificado de origem inválido: Full (strict) exige um certificado válido na origem; use Full só se não houver alternativa.
- **Loop de redirecionamento**: modo Flexible com a origem forçando https, ou redirecionamento apontando para si mesmo.
- **www inacessível**: falta o registro para o www ou ele não está proxied.
- **Email desaparecido**: você sobrescreveu os registros MX: restaure-os imediatamente.

## Regras
- Uma única mudança por vez nos DNS, verificada antes da seguinte.
- Nunca credenciais ou tokens no chat ou em comandos compartilhados.
- "Feito" apenas com os comandos de verificação executados e o respectivo resultado.
