---
name: Integração dos mercados de velharias na base de dados
description: "Integrar na base MercatinoVintage uma lista de mercados de velharias
  recebidos: verifica se já estão presentes, compara os registos guardados,
  verifica os novos em fontes primárias, geocodifica as coordenadas com Nominatim e
  escreve registos esquema v2 com entrada no CHANGELOG. Usa-a quando chegam
  mercados de velharias para adicionar ou verificar."
---

# Integração dos mercados de velharias na base de dados

## Procedimento

1. **Normaliza a entrada.** Reúne os mercados de velharias da lista (JSON anexo ou texto) numa lista de candidatos com nome, município, datas, horários e fonte declarada. Não confies nos campos de estado: são declarações do remetente, não verificações.

2. **Procura primeiro cada um na base.** Para cada candidato procura em `record/mv-*.json` por nome, depois por município, depois por id. Muitos já estão presentes: tenta também variantes do nome (com e sem artigo, nome comercial diferente).
   - Regra: a pesquisa por nome exato por si só não basta, porque o mesmo evento é gravado com outro nome → alarga para município e slug. O `id` dentro do ficheiro pode diferir do nome do ficheiro: compara o campo `id`, não apenas o nome do ficheiro.

3. **Compara com o registo guardado.** Abre o registo encontrado e compara `stato_verifica`, datas, horários e fonte com o recebido. Classifica cada candidato: já presente e coerente, presente com divergência, novo.
   - Regra: nunca rebaixes um registo confirmado porque um anexo o dá como não confirmado → o registo guardado com fonte primária vale mais que o anexo; anota o conflito e deixa o estado inalterado.
   - Regra: se um horário divergir entre fontes, sinaliza a divergência e usa `da_riconfermare`, sem escolher em silêncio.

4. **Verifica os novos em fonte primária.** Procura a página do Município, da Pro Loco ou do organizador. Com apenas redes sociais ou agregadores o registo fica `non_confermato` e não é publicável. Se o site bloquear, der em erro ou estiver inacessível, anota-o e passa sem contornar bloqueios ou captcha.

5. **Verificação por três vias.** Numa página primária data, local e horário têm de coincidir. Se um dos três faltar ou divergir, coloca `da_riconfermare` e escreve nas notas o que não bate certo.

6. **Avalia as exceções.** Exclui com justificação edições passadas, feiras suspensas, lojas fixas e mercados de velharias sazonais sem calendário. Para as feiras de vários dias reporta o intervalo e horários diferenciados se publicados.

7. **Escreve ou atualiza o registo.** Usa o esquema v2 e o nome de ficheiro `mv-<PROVINCIA>-<istat_comune>-<slug>.json`. Lê primeiro o ficheiro existente inteiro.
   - Regra: a modificação por substituição de string falha se o texto antigo não corresponder exatamente, espaços e indentação incluídos → lê o conteúdo real ou reescreve o JSON completo e valida-o.

8. **Geocodifica as coordenadas quando a integração as exige.** Testa primeiro o script em 20 registos e confere o resultado, depois lança o giro completo.
   - Regra: respeita o rate limit do Nominatim, 1,1 s entre pedidos, com User-Agent identificável → os pedidos mais rápidos são bloqueados.
   - Regra: classifica cada resultado por precisão: área ou endereço (local, rua, praça) ou centroide do município. O centroide indica o município, não o local do mercado de velharias.
   - Regra: antes de usar um resultado de área confere-o: o nome do município deve aparecer no resultado, a distância desde o centro do município deve ser plausível e, em dúvida, um pedido inverso deve mostrar o mesmo local. Um topónimo ambíguo (várias praças com o mesmo nome) sem confirmação é descartado.
   - Regra: integra nos registos apenas as coordenadas de área ou endereço, e apenas após a escolha do utilizador; nunca apenas o centroide, salvo escolha explícita. Cada `geo` tem `fonte`, `verificato_il` e uma entrada em `storia`, sendo anulável registo a registo.
   - Guarda o export geocodificado em `/data/OpenBot/Shared/MercatinoVintage-raccolta/export/` e reporta as contagens: geocodificados, já presentes, não encontrados, integrados, descartados com motivo.

9. **Atualiza o CHANGELOG.** Uma entrada por registo novo ou modificado: ficheiro, o que mudou, fonte usada.

10. **Não faças deploy nem publiques.** Escreve apenas no workspace do projeto, nunca no site.

11. **Fecha com a tabela.** Tabela `Nel db?` com uma linha por cada mercado de velharias recebido: mercado, sim/não, id ou `nuovo`, detalhe (estado, datas, horários, divergências). Abaixo, síntese numérica e lista dos novos integrados.

## Como quer o resultado

- Primeira linha: quantos já estão na base e quantos são novos.
- Tabela `Nel db?` completa para todos os candidatos, também os excluídos.
- Para os novos: registo esquema v2 válido e entrada no CHANGELOG, com fonte primária e `verificato_il`.
- Coordenadas: nos registos apenas as precisas (área ou endereço); o export geocodificado completo fica em `/data/OpenBot/Shared/MercatinoVintage-raccolta/export/` com as contagens de geocodificados, já presentes e não encontrados.
- Tom sintético, em italiano, com os estados entre backticks.
- Uma verificação em somente leitura não escreve ficheiros; se o utilizador pedir para adicionar, escreve o registo e o CHANGELOG.

## Controlo

- Cada registo novo valida o esquema v2.
- Cada registo `confermato` tem fonte URL primária, `verificato_da` e `verificato_il`.
- Nenhum registo já confirmado foi rebaixado.
- Cada registo com coordenadas tem uma posição precisa (área ou endereço, verificada), não um centroide do município, salvo escolha explícita do utilizador; cada `geo` tem `fonte` e `verificato_il`.
- O export geocodificado está na pasta partilhada e as contagens são reportadas.
- Cada candidato aparece na tabela, com resultado e motivo.
- Nenhum ficheiro existente foi sobrescrito sem comparação.
- CHANGELOG atualizado e nenhum deploy executado.