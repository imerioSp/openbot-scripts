---
name: Prüfung von Flohmärkten
description: Prüft und integriert Listen von Floh- und Vintage-Märkten in die Datenbank
  MercatinoVintage. Nutze sie, wenn der Nutzer Märkte einklopft und fragt, ob sie schon
  in der Datenbank sind, ob sie integriert werden können oder verworfen werden müssen.
---

# Prüfung von Flohmärkten

## Erwartetes Ergebnis

Für jeden Markt der Liste: klar, ob er schon in der Datenbank ist, ob er neu und verifiziert
ist, oder warum er verworfen wird. Nur verifizierte Datensätze kommen in die Datenbank;
ein unbestätigter Markt wird nicht als sicher dargestellt.

## Ablauf

1. **Prüfe Regeln und Schema.** Lies `/data/OpenBot/Shared/MercatinoVintage-schema-record-checklist-verifica.md` und den v2-Vertrag `/data/OpenBot/Shared/MercatinoVintage-contratto-v2-italia-2026-12-14.md`. Bestätige die Datenbankstruktur in `/data/OpenBot/Shared/MercatinoVintage-raccolta/`: `record/` (ein JSON pro Markt), `giri/` (Ergebnis jedes Durchgangs), `export/`, `stato.json`, `CHANGELOG.md`.
2. **Normalisiere die Liste.** Extrahiere je Markt Name, Gemeinde und Provinz (fehlen sie, melde es), Datum oder Rhythmus, Öffnungszeiten, Adresse/Zone und angegebene Quelle. Rate keine fehlenden Felder.
3. **Vergleiche mit der Datenbank.** Glieche nach Name + Gemeinde/Provinz ab, nicht nur nach Name. Bei bestehenden Treffern Datum, Ort, Uhrzeit, Quelle und Zustand vergleichen; Abweichungen und Konflikte melden, ohne Korrektes zu überschreiben. Bei neuen drei Dinge an der Primärquelle prüfen (Gemeinde, Pro Loco, Veranstalter): Datum, Ort, Uhrzeit. Nur Social oder Aggregator: `non_confermato`. Konflikt zwischen Quellen: `da_riconfermare`. Ein unverifizierter Datensatz bleibt `non_confermato` und wird nicht veröffentlicht.
4. **Schreibe die Datensätze.** Schema v2, ein JSON pro neuem oder aktualisiertem Markt in `record/`, ein Eintrag in `giri/` für das Ergebnis des Durchgangs, ein Eintrag in `storia` für jede Änderung (wer, wann, was) und eine Zeile in `CHANGELOG.md`. Ist er nicht neu, aktualisiere nur, was die Prüfung rechtfertigt.
5. **Schließe mit der Zusammenfassung.** Gefunden, verifiziert, verworfen und warum; neu hinzugefügte Datensätze; offene Abweichungen; ungeprüfte Felder. Sage klar, was du nicht prüfen konntest.

## Einschränkungen

- Nicht veröffentlichen, die Site nicht ändern, Veranstalter oder Dritte nicht kontaktieren, keine Formulare ausfüllen, nicht ausgeben oder kaufen.
- Kein aggressives Scraping, keine Umgehung von Blocks oder Captchas: stoppen und melden.
- Vor einer neuen Provinz folge der Provinz-Reihenfolge in `/data/OpenBot/Shared/MercatinoVintage-slice0/sito/src/lib/regioni.ts`, eine Provinz pro Durchgang.
- Innerhalb von 7 Tagen und 48 Stunden vor dem Event erneut prüfen, wie es die Prüfregeln verlangen.

## Erfolgsprüfung

Lies die geschriebenen Dateien erneut, validiere das v2-Schema der neuen Datensätze, zähle
die Datensätze vorher und nachher und vergleiche die Zusammenfassung mit den CHANGELOG-
Zeilen. Stimmt eine Datei nicht, korrigiere sie vor der Ablieferung.
