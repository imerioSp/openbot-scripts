---
name: Verificação de mercados
description: Verifica e integra listas de mercados de velharia e vintage na base
  MercatinoVintage. Usa-a quando o utilizador cole mercados e pergunte se já estão na
  base, se podem ser integrados ou se devem ser descartados.
---

# Verificação de mercados

## Resultado esperado

Para cada mercado da lista: explícito se já está na base, se é novo e verificado, ou por
quê deve ser descartado. Só os records verificados entram na base; um mercado não
confirmado não é apresentado como certo.

## Fluxo

1. **Confere as regras e o esquema.** Lê `/data/OpenBot/Shared/MercatinoVintage-schema-record-checklist-verifica.md` e o contrato v2 `/data/OpenBot/Shared/MercatinoVintage-contratto-v2-italia-2026-12-14.md`. Confirma a estrutura da base em `/data/OpenBot/Shared/MercatinoVintage-raccolta/`: `record/` (um JSON por mercado), `giri/` (resultado de cada ronda), `export/`, `stato.json`, `CHANGELOG.md`.
2. **Normaliza a lista.** Para cada mercado extrai nome, município e província (se faltarem, assinala), data ou recorrência, horários, endereço/área e fonte declarada. Não adivinhes campos em falta.
3. **Compara com a base.** Emparelha por nome + município/província, não só por nome. Para os matches existentes compara data, local, hora, fonte e estado; assinala discrepâncias e conflitos sem sobrescrever o que está certo. Para os novos, verifica na fonte primária (município, Pro Loco, organizador) três coisas: data, local, hora. Só social ou agregador: `non_confermato`. Conflito entre fontes: `da_riconfermare`. Um record sem verificação continua `non_confermato` e não é publicado.
4. **Escreve os records.** Esquema v2, um JSON por mercado novo ou atualizado em `record/`, entrada em `giri/` para o resultado da ronda, entrada em `storia` para cada alteração (quem, quando, o quê) e linha em `CHANGELOG.md`. Se não for novo, atualiza só o que a verificação justifica.
5. **Fecha com a síntese.** Encontrados, verificados, descartados e porquê; novos records adicionados; discrepâncias abertas; campos não controlados. Diz claramente o que não conseguiste verificar.

## Vincoli

- Não publiques, não modifiques o site, não contactes organizadores nem terceiros, não te inscrevas em formulários, não gastes nem compres.
- Sem scraping agressivo nem contornar bloqueios ou captchas: para e assinala.
- Antes de uma província nova, segue a ordem das províncias em `/data/OpenBot/Shared/MercatinoVintage-slice0/sito/src/lib/regioni.ts`, uma província por ronda.
- Reconfere em 7 dias e 48 horas antes do evento, como pedem as regras de verificação.

## Verificação de sucesso

Relê os ficheiros escritos, valida o esquema v2 dos novos records, conta os records antes
e depois, e compara a síntese com as linhas do CHANGELOG. Se um ficheiro não bater certo,
corrige-o antes de entregar.
