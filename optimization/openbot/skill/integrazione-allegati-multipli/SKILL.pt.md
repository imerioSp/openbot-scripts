---
name: Integração de vários anexos
description: "Integra vários anexos (JSON, JSONL, CSV) numa base de dados ou dataset num único turno, um ficheiro de cada vez com checkpoints: valida, compara os duplicados, guarda os registos e reporta as contagens por ficheiro. Usa-a quando chegam vários ficheiros para unir ou quando um turno longo com muitos anexos pode falhar a meio."
---

# Integração de vários anexos

## Resultado esperado

Todos os anexos válidos ficam integrados sem duplicados, e um ficheiro partido ou um turno interrompido não perde o trabalho já feito nem obriga o utilizador a reenviar os ficheiros.

## Procedimento

1. **Inventário.** Lista cada anexo com nome, dimensão e número de registos esperado. Se um ficheiro não for legível ou estiver truncado, sinaliza-o e prossegue com os restantes.
2. **Um ficheiro de cada vez.** Valida a estrutura antes de tocar a base de dados: parsing bem-sucedido, campos obrigatórios presentes, tipos coerentes. Um ficheiro inválido é saltado com o motivo, não bloqueia os outros.
3. **Chave de deduplicação.** Decide a chave antes de inserir (id externo, URL, nome+cidade, hash do registo) e compara cada registo tanto com a base de dados como com o que já inseriste neste turno.
4. **Checkpoint.** Depois de cada ficheiro gravado em disco, guarda um pequeno estado: ficheiro processado, registos inseridos e saltados, timestamp. Se o turno morrer, o retry recomeça daí sem duplicar.
5. **Inserção por lotes, uma transação por ficheiro.** Tudo o ficheiro ou nada: não deixes um ficheiro meio integrado.
6. **Verificação final.** Conta os registos na base antes e depois e compara com o checkpoint. Reporta por cada ficheiro: lidos, válidos, inseridos, duplicados saltados, erros.

## Restrições

- Após um erro parcial não peças ao utilizador para reenviar os ficheiros: retoma do checkpoint.
- Não confies nas contagens declaradas: conta os registos reais.
- Um duplicado é saltado, não atualizado, se o utilizador não pediu um merge.
- Não colés anexos inteiros no relatório: apenas contagens e poucos exemplos.
- Se um anexo contém dados pessoais, não os copies no checkpoint nem no relatório.

## Verificação

- Base de dados: registos totais = registos iniciais + inseridos, e nenhum duplicado na chave.
- Para cada ficheiro existe um checkpoint marcado como concluído, ou o motivo da exclusão.
- O relatório contém as cinco contagens por ficheiro.