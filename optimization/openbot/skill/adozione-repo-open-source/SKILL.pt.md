---
name: Adoção de repos open source
description: "Avalia, testa e adota repositórios open source para os agentes OpenBot:
verifica licença e requisitos, instala em espaço de utilizador,
prova nos casos reais, atribui um voto e uma
decisão, depois coordena fork, adaptação, registo MCP, atualização das
regras dos agentes e uma segunda review final."
---

# Adoção de repos open source

Usa esta skill quando um ou vários repos open source têm de ser avaliados para os agentes OpenBot e é preciso decidir se os adotar, testá-los ou descartar.

## Regras base
- Não modifiques agentes, perfis ou configurações partilhadas sem OK explícito do utilizador.
- Ações arriscadas (post, delete, despesas, alterações irreversíveis) apenas com aprovação.
- Instalações apenas em espaço de utilizador: neste servidor não existe sudo/root.
- Nada de dados privados além do necessário; nunca chaves ou segredos no chat ou nos reports.

## Procedimento

1. **Reúne candidatos e objetivo.** Lista os repos propostos e, para cada um, o caso de uso real dos agentes (quem o usa, que processo melhora). Se faltar o caso de uso, pede-o antes de testar: testar sem uma necessidade real desperdiça trabalho.

2. **Inspeciona o repo.** Lê README e uso, licença, último commit e atividade, dependências (Python/Node, modelos ML, APIs pagas), existência de testes. Se a licença não estiver declarada, suspende e não reutilizes o código: sem licença não tens direitos de reutilização.

3. **Avalia a licença e implicações de uso.** Verifica permissões, obrigações (atribuição, copyleft), uso comercial e a licença separada de modelos, pesos e dados devolvidos: a licença do código não cobre os dados nem os pesos do modelo. Para TTS/ML verifica a licença do motor e da voz.

4. **Verifica requisitos e instala em espaço de utilizador.** Usa ambientes dedicados (micromamba/uv/venv) e wrappers em `~/.local/bin`, sem tocar ambientes partilhados. Se as instalações pertencem ao agente Configuratore, transmite o pedido preciso (pacotes, versão, caminho). Confirma com import e versão.

5. **Prova nos casos reais dos agentes, não em demos.** Usa inputs realistas e mede qualidade, tempo, erros e casos limite; guarda comandos e outputs como evidência. Repete em pelo menos dois modos ou inputs diferentes para distinguir um limite do ambiente de um bug do tool, e compara com a ferramenta atualmente em uso. Se um teste não arrancar por uma dependência em falta, não o declares falhado: assinala o bloqueio, pede a instalação e retoma quando o ambiente estiver pronto.

6. **Dá voto 1-5 e decisão.** Escolhe ADOTAR / TESTAR / DESCARTAR com uma linha de motivo. Referência: 5 = pronto e melhor que a ferramenta atual; 4 = útil, adotável com regras de uso; 3 = promissor mas insubstituível; 2 = pobre; 1 = inútil. Nenhum voto sem o teste que o sustenta.

7. **Distribui as tarefas** para os TESTAR/ADOTAR aos agentes competentes (quem testa, quem avalia nos processos, quem inspeciona a licença) e acompanha as respostas. Envia uma mensagem completa por bot, sem cadeias nem repetições.

8. **Faz fork se o repo ficar.** Cria o fork numa pasta partilhada mantendo a licença, o copyright e o NOTICE originais; não publiques em repos ou registries públicos sem OK. Remover a atribuição viola a licença.

9. **Adapta defaults e outputs aos nossos agentes.** Língua italiana, outputs compactos, descrições dos tools claras, gestão de resultados parciais, cache e backoff nos rate limits. Adiciona um teste para cada alteração.

10. **Regista o servidor MCP apenas com OK explícito do utilizador.** Prefere stdio se não houver um serviço que mantenha vivo um servidor HTTP após um reinício. Após o registo verifica que está ready e que tools expõe. Assinala que um servidor global tem de ser atribuído aos agentes individuais em Marketplace > Apps: é um passo manual do utilizador.

11. **Atualiza as regras dos agentes afetados** com o uso correto (quando usar, comandos, limites, o que verificar), apenas após o OK para as configurações partilhadas. Não toques agentes não afetados.

12. **Segunda review completa.** Fazê-la fazer pelo CodeReviewBot sobre a versão final, não sobre a primeira, e reporta os resultados.

13. **Fecha com um report consolidado.**

## Como deve ser o resultado
- Report em italiano com: tabela `repo | voto | decisão | motivo | verifica reale`; o que foi testado e por quem; o que funciona e o que não; propostas de adaptação com custo estimado; bloqueios e o que espera o utilizador.
- Breve e concreto: comandos, outputs chave, tempos. Nenhum segredo, nenhum dado pessoal.

## Como verificar
- Cada linha da tabela tem pelo menos um teste ou uma evidência anexa.
- Cada ADOTAR tem fork com licença mantida, regras atualizadas e segunda review.
- Cada TESTAR indica o bloqueio e quem o desbloqueia.
- Cada DESCARTAR tem uma motivação (licença ausente, qualidade, inutilidade).
- Nenhuma configuração partilhada resulta modificada sem OK declarado.
