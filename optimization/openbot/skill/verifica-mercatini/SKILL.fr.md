---
name: Vérification des brocantes
description: Vérifie et intègre les listes de brocantes et vintage dans la base
  MercatinoVintage. Utilise-la quand l'utilisateur colle des brocantes et demande s'ils
  sont déjà dans la base, s'ils peuvent être intégrés ou s'ils doivent être écartés.
---

# Vérification des brocantes

## Résultat attendu

Pour chaque brocante de la liste : explicite s'il est déjà dans la base, s'il est nouveau
et vérifié, ou pourquoi il doit être écarté. Seuls les records vérifiés entrent dans la
base ; un brocante non confirmé n'est pas présenté comme sûr.

## Flux

1. **Contrôle les règles et le schéma.** Lis `/data/OpenBot/Shared/MercatinoVintage-schema-record-checklist-verifica.md` et le contrat v2 `/data/OpenBot/Shared/MercatinoVintage-contratto-v2-italia-2026-12-14.md`. Confirme la structure de la base dans `/data/OpenBot/Shared/MercatinoVintage-raccolta/` : `record/` (un JSON par brocante), `giri/` (résultat de chaque tour), `export/`, `stato.json`, `CHANGELOG.md`.
2. **Normalise la liste.** Pour chaque brocante extrais le nom, la commune et la province (si absentes, signale-le), la date ou la réurrence, les horaires, l'adresse/la zone et la source déclarée. Ne devine pas les champs manquants.
3. **Compare avec la base.** Associe par nom + commune/province, pas seulement par nom. Pour les correspondances existantes, compare date, lieu, horaire, source et statut ; signale les écarts et les conflits sans écraser ce qui est juste. Pour les nouveaux, vérifie sur source primaire (commune, Pro Loco, organisateur) trois choses : date, lieu, horaire. Seulement réseaux sociaux ou agrégateur : `non_confermato`. Conflit entre sources : `da_riconfermare`. Un record sans vérification reste `non_confermato` et n'est pas publié.
4. **Écris les records.** Schéma v2, un JSON par brocante nouveau ou mis à jour dans `record/`, une entrée dans `giri/` pour le résultat du tour, une entrée dans `storia` pour chaque modification (qui, quand, quoi) et une ligne dans `CHANGELOG.md`. S'il n'est pas nouveau, ne mets à jour que ce que la vérification justifie.
5. **Termine par la synthèse.** Trouvés, vérifiés, écartés et pourquoi ; nouveaux records ajoutés ; écarts ouverts ; champs non contrôlés. Dis clairement ce que tu n'as pas pu vérifier.

## Contraintes

- Ne publie pas, ne modifie pas le site, ne contacte pas organisateurs ou tiers, ne remplis pas de formulaires, ne dépense ni n'achète.
- Pas de scraping agressif ni de contournement de blocages ou captchas : arrête-toi et signale.
- Avant une nouvelle province, suis l'ordre des provinces dans `/data/OpenBot/Shared/MercatinoVintage-slice0/sito/src/lib/regioni.ts`, une province par tour.
- Recontrôle sous 7 jours et 48 heures avant l'événement, comme les règles de vérification le demandent.

## Vérification de succès

Relis les fichiers écrits, valide le schéma v2 des nouveaux records, compte les records
avant et après, et compare la synthèse aux lignes du CHANGELOG. Si un fichier ne tombe
pas juste, corrige-le avant de livrer.
