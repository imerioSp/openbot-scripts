---
name: Verificación de mercadillos
description: Verifica e integra listas de mercadillos de segunda mano y vintage en la
  base MercatinoVintage. Úsala cuando el usuario pegue mercadillos y pregunte si ya
  están en la base, si se pueden integrar o si hay que descartarlos.
---

# Verificación de mercadillos

## Resultado esperado

Por cada mercadillo de la lista: explícito si ya está en la base, si es nuevo y verificado,
o por qué debe descartarse. Solo los records verificados entran en la base; un mercadillo
no confirmado no se presenta como seguro.

## Flujo

1. **Revisa las reglas y el esquema.** Lee `/data/OpenBot/Shared/MercatinoVintage-schema-record-checklist-verifica.md` y el contrato v2 `/data/OpenBot/Shared/MercatinoVintage-contratto-v2-italia-2026-12-14.md`. Confirma la estructura de la base en `/data/OpenBot/Shared/MercatinoVintage-raccolta/`: `record/` (un JSON por mercadillo), `giri/` (resultado de cada ronda), `export/`, `stato.json`, `CHANGELOG.md`.
2. **Normaliza la lista.** Para cada mercadillo extrae nombre, municipio y provincia (si faltan, señalalo), fecha o recurrencia, horarios, dirección/zona y fuente declarada. No adivines campos faltantes.
3. **Compara con la base.** Empareja por nombre + municipio/provincia, no solo por nombre. Para los matches existentes compara fecha, lugar, horario, fuente y estado; señala discrepancias y conflictos sin sobreescribir lo correcto. Para los nuevos, verifica en fuente primaria (municipio, Pro Loco, organizador) tres cosas: fecha, lugar, horario. Solo social o agregador: `non_confermato`. Conflicto entre fuentes: `da_riconfermare`. Un record sin verificación sigue `non_confermato` y no se publica.
4. **Escribe los records.** Esquema v2, un JSON por mercadillo nuevo o actualizado en `record/`, entrada en `giri/` para el resultado de la ronda, entrada en `storia` para cada modificación (quién, cuándo, qué) y línea en `CHANGELOG.md`. Si no es nuevo, actualiza solo lo que la verificación justifica.
5. **Cierra con la síntesis.** Encontrados, verificados, descartados y por qué; records nuevos añadidos; discrepancias abiertas; campos no controlados. Di claramente lo que no has podido verificar.

## Vincoli

- No publiques, no modifiques el sitio, no contactes organizadores ni terceros, no te inscribas en formularios, no gastes ni compres.
- Nada de scraping agresivo ni saltarse bloqueos o captchas: para y señala.
- Antes de una provincia nueva, sigue el orden de las provincias en `/data/OpenBot/Shared/MercatinoVintage-slice0/sito/src/lib/regioni.ts`, una provincia por ronda.
- Revisa de nuevo en 7 días y 48 horas antes del evento, según las reglas de verificación.

## Verificación de éxito

Relee los ficheros escritos, valida el esquema v2 de los nuevos records, cuenta los
records antes y después, y compara la síntesis con las líneas del CHANGELOG. Si un
fichero no cuadra, corrígelo antes de entregar.
