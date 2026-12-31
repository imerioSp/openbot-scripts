---
name: canva-app-mockup
description: "Procedimento para gerar um mockup de app móvel com Canva a partir de um brief de design: escolher o formato, descrever views, tokens, componentes e estados, gerar o design, aguardar a conclusão do job, ler o conteúdo e partilhar as ligações de visualização e edição. Inclui comparação com um mockup HTML existente e seleção da opção a aplicar."
---

# Canva para mockup de app móvel (Washi & Sumi)

## Objetivo
Gerar um mockup visual de uma app móvel com Canva, partindo de um brief de design, e compará-lo com um mockup HTML existente para que o utilizador possa escolher qual aplicar.

## Quando usar
Quando o utilizador pede para usar Canva no redesign de uma web app e quer ver ambas as opções (Canva + mockup existente) antes de decidir.

## Steps

1. Reúne o brief: views da app, direção visual, tokens de cor, layout, componentes, estados, línguas, restrições (nenhum tracker/ads, nenhum asset externo).

2. Chama create-design com o brief (descrição completa em italiano, incluindo views, elementos por ecrã, paleta, fontes, requisitos de acessibilidade: target >=44px, contraste AA/AAA, nunca só cor), o formato (ex. Mobile App ou deixa o Canva escolher), o user_intent (breve descrição do propósito).

3. Aguarda a conclusão: usa get-create-design-async-job com job_id e continuation_token, respeitando polling_policy.wait_seconds entre uma chamada e outra.

4. Lê o design: read-design com design_id para obter metadados, páginas e conteúdo.

5. Exporta se necessário: export-design para imagem/PDF se o utilizador quiser um ficheiro para descarregar.

6. Compara com a opção existente (ex. mockup HTML em /data/OpenBot/Shared/): tabela com formato, views, interatividade, navegação, verificação visual, handoff para FrontendBot.

7. Pede ao utilizador para escolher: não apliques nada até ele escolher. Quando escolhe Canva, guarda a escolha como skill para o futuro e partilha as ligações.

## Resultado esperado
- Ligações de visualização e edição do design do Canva
- Comparação com a alternativa
- Skill guardada para reutilização futura

## Exemplo concreto (il progetto)
- Brief: 9 páginas 1080x1920, Home, Níveis, Jogo, Definições, drawer, hint sheet, fim de nível, IT/EN
- Paleta: claro #f6f1e7 papel, escuro #141619 grafite, alto contraste #fff/#000, acento #9e2b25
- Estados da célula: vazia, marcada, preta, erro, focus, hover, desativada
- Restrições: nenhum tracker, nenhuma publicidade, nenhum asset externo, mudança de idioma imediata
- Resultado: design DAHe8yyr05Y, https://canva.link/dz3rbzazub4wtuc, https://www.canva.com/d/B7X_HBuNdssUF69

## Notas
- O Canva usa os créditos do utilizador: antes de gerar imagens/vídeos/áudio, lê o preço e pede confirmação. Este caso era texto/layout, nenhum custo generativo.
- O design do Canva é editável mas estático: para a implementação em produção tem de ser exportado ou recriado em código pelo FrontendBot.