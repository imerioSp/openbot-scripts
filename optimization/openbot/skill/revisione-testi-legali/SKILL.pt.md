---
name: revisione-testi-legali
description: Relê drafts e páginas legais (privacidade, cookies, termos, contactos, disclaimer) de um site ou produto digital, lista os problemas por gravidade, propõe o texto correto pronto a colar e separa o que deve ser confirmado pelo titular ou por um advogado.
---

# Revisão de textos legais (não é aconselhamento jurídico)

## Objetivo
Dar uma revisão concreta de um texto legal: o que falta, o que é arriscado ou incoerente, o que reescrever.

## Procedimento
1. **Perímetro**: lê o texto ou os ficheiros indicados e reconstrói o que o produto faz (dados recolhidos, cookies/analytics, pagamentos, menores, contas, upload de conteúdos de terceiros). Quando há código ou config, compara o texto com o comportamento real (tags, scripts, banners, storage, cookies efetivos).
2. **Comparação com os factos conhecidos**: titular, morada, NIF, domínio, contactos, providers, datas. Nunca inventes estes dados: se faltarem, escreve `[A CONFIRMAR]`.
3. **Controlo por documento**:
   - privacidade: base jurídica, finalidade, conservação, destinatários/transferências extra-EEE, direitos, contactos, prova do consentimento (art. 7 RGPD, ex. log de servidor e não apenas a escolha no browser).
   - cookies/consentimento: categorias reais, consentimento antes dos scripts, recusa tão fácil quanto a aceitação, link «Gerir consentimento», sinais (ex. Consent Mode) negados por defeito, coerência texto-código (sem consentimento a tag carrega ou não?).
   - termos: idade mínima, uso aceitável, conteúdos de utilizador, responsabilidade, rescisão se consumidor.
   - disclaimer: limites do serviço (ex. resultado não garantido).
   - contactos/dados da empresa onde exigido.
4. **Fontes normativas**: para uma norma ou uma sentença usa gov-it-legal-mcp (Normattiva, TAR/CdS) e cita artigo e link; lembra que o texto MCP não é oficial e deve ser verificado na Gazzetta Ufficiale ou no portal GA.
5. **Classifica** cada problema como **bloqueante**, **alto**, **médio**, **baixo**, com o porquê numa linha.
6. **Correção**: para cada ponto escreve o texto sugerido pronto a colar.
7. **Fecho**: lista `a confirmar com o titular/advogado` e, se pedido, comenta as lacunas nas issues Jira sem mudar o estado nem o atribuído.

## Controlos rápidos que evitam erros frequentes
- O texto diz o mesmo que o código (carregamento de scripts, duração da conservação, opções de consentimento).
- Nomes de normas corretos (ex. diretiva ePrivacy, não "eIDeA"); datas e tempos verbais coerentes; nada de duplicados.
- Para AdSense/anúncios no EEE/UK: verificar o requisito Google de CMP certificada quando se usa um banner próprio.
- Nenhum dado pessoal ou secret nos textos de exemplo.

## Output
1. Resumo em 2-3 linhas com o número de bloqueantes.
2. Lista por gravidade: `[gravidade] problema → correção sugerida`.
3. Textos prontos a colar.
4. A confirmar.

## Verificação
- Nenhum dado inventado; cada placeholder está marcado.
- Cada problema tem uma correção pelo menos esboçada.
- Está claro que não é um parecer jurídico e quando é preciso um advogado ou um contabilista.
