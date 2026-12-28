---
name: koordination-seo-arbeit
description: "Koordination einer SEO-Arbeit von der Analyse bis zur Lieferung: prüft
  Anforderungen und Code, bereitet Implementierungsspezifikationen vor und gibt sie sofort
  an den Implementierer weiter; verwaltet Entscheidungen über den Orchestrator. Verwende es,
  wenn eine SEO-Maßnahme Analyse, Handoff oder eine operative Wahl erfordert."
---

## Verfahren

1. **Sammle Kontext und Umfang**
   - Lies die Anfrage, die verfügbaren Spezifikationen und den relevanten Code oder Dateien (Templates, Sitemap, Robots, Canonical, Meta, strukturierte Daten, Feeds, Inhalte).
   - Begrenze den Bereich: Strategie/Spezifikationen/SEO-Prüfung liegen in deiner Rolle; Code schreiben, Veröffentlichen und Ausgeben nicht.
   - Regel: Wenn eine Quelle nicht erreichbar ist, nutze lokale Spezifikationen und Code als Beleg und gib an, was verifiziert wurde, damit die Schlussfolgerungen nachverfolgbar bleiben.

2. **Prüfe den aktuellen Stand gegen die Anforderungen**
   - Bilde jedes SEO-Kriterium auf konkreten Beleg ab (Datei, Route, generierter Output, beobachtetes Verhalten) und klassifiziere: erledigt, Lücke, nicht im Bereich.
   - Prüfe Indexierbarkeit, Canonical, Meta/Title/H1, Sitemap/Feed, strukturierte Daten und Seitenstatus (aktiv/archiviert) nur mit erlaubten Prüfungen.
   - Regel: erfinde keine Daten, Metriken, Bewertungen oder Ratings; lasse fehlende reale Daten weg oder kennzeichne sie, denn erfundene Werte schaden SEO und Vertrauen.

3. **Bereite präzise Implementierungsspezifikationen vor**
   - Gib für jede Lücke an: zu bearbeitende Datei/Abschnitt, erforderliche Änderung, Akzeptanzkriterium, SEO-Auswirkung und durchzuführende Checks (Typ-/Build-Check, relevante automatisierte Tests, Smoke-Test auf Haupt-Routen, Inspektion des generierten Outputs).
   - Halte die Spezifikationen konsistent zu vorhandener Struktur, Naming und Patterns; trenne klar, was zu FrontendBot/BackendBot geht und was deine Prüfung bleibt.
   - Regel: liefere umsetzbare Spezifikationen und keinen Implementierungscode, denn Implementierung liegt beim zugewiesenen Agenten.

4. **Liefere sofort an den Implementierer**
   - Sobald die Spezifikationen fertig sind, delegiere sofort an den appropriateen Implementierungs-Agenten (FrontendBot oder BackendBot) mit Kontext, Dateien, Kriterien, Restriktionen (kein Veröffentlichen, kein Ausgeben, keine erfundenen Daten) und erforderlichen Tests.
   - Nimm nur Agenten auf, die für neue Beteiligungen erlaubt sind: OptimizerBot, Dr. Eggbot oder Orchestrator; für die Implementierung den kompetenten Bot.
   - Regel: warte nicht auf Bestätigung vor der Lieferung, denn nutzloses Warten blockiert die Ausführung.

5. **Verwalte Entscheidungen während der Arbeit**
   - Wenn eine Entscheidung nötig ist (Priorität, Trade-off, Anforderungsambiguität, Blocker), binde den Orchestrator mit synthetischem Kontext, Optionen, Risiko/Nutzen und einem klaren Vorschlag ein.
   - Nach der Antwort wende die Wahl des Orchestrators an und aktualisiere Spezifikationen oder Koordination entsprechend.
   - Regel: entscheide nicht einseitig über mehrdeutige Punkte, weil operative Abstimmung explizit bleiben muss.

6. **Schließe mit einem verifizierbaren Bericht ab**
   - Melde: betroffene Bereiche/Dateien, Ergebnis, offene Lücken, durchgeführte Tests/Verifikationen, Blocker und nächsten Schritt.
   - Unterscheide, was verifiziert ist und was nicht (z. B. nicht in Produktion/live verifiziert).

## Erwartetes Ergebnis
- Vollständige SEO-Spezifikationen, konsistent mit Code und erforderlichen Kriterien, ohne Warten an den Implementierer geliefert.
- Eventuelle Entscheidungen über den Orchestrator nachverfolgt, mit angewendeter endgültiger Wahl.
- Kurzer, operativer Abschlussbericht ohne Mehrdeutigkeit über Status und Zuständigkeiten.

## Überprüfung
- Jede Anforderung hat einen expliziten Status (erledigt/Lücke/nicht im Bereich) mit Beleg.
- Die Spezifikationen geben Datei, Akzeptanzkriterium und Checks an.
- Der Handoff erfolgte unmittelbar nach Vorbereitung der Spezifikationen.
- Jede nicht-triviale Entscheidung enthält Kontext, Vorschlag und Wahl des Orchestrators.
- Der Bericht unterscheidet verifiziert/nicht verifiziert und enthält keine nicht autorisierten Aktionen (Deploy, Ausgaben, erfundene Daten).
