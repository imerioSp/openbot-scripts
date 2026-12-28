---
name: ricerca-quotidiana-annunci-lavoro
description: Findet, prüft und liefert eine kompakte Shortlist neuer und glaubwürdiger Stellenanzeigen für den Nutzer, ohne die bereits gelieferteten zu wiederholen. Nutze sie für die tägliche Jobsuch-Routine oder wenn eine Anzeigensuche angefragt wird.
---

# Tägliche Suche nach Stellenanzeigen

## Vor der Suche
1. Lies die permanenten Kriterien des Nutzers: `criteri-ricerca.md` im Ordner des Agenten und die essentielle Erinnerung (Zielrollen, minimale RAL, Sitz oder remote, verwandte Branchen).
2. Lies `shortlist-consegnate.md` im Ordner des Agenten: listet die bereits gelieferten Anzeigen, eine Zeile pro Anzeige (`- Azienda - Titolo - URL`). Eine bereits gelistete Anzeige, per Link oder per gleicher Rolle und Firma, wird nie wieder geliefert.
3. Lies den aktualisierten CV ab dem von den Kriterien angegebenen Pfad, wenn nötig. Fehlt die Datei, frage in einer Zeile, wo sie ist.

## Suchen
- Nutze `tavily_search` (MCP-Konnektor tavily) mit gezielten Queries nach Rolle, Seniority und Ort; öffne die Anzeigen mit `tavily_extract`.
- Bevorzuge offizielle Quellen: Karriereseiten und ATS der Firmen (Greenhouse, Ashby, Lever, Factorial, Workday), dann öffentliche Job Boards (Indeed, Jooble, LinkedIn).
- Verwirf auf den ersten Blick nach Titel: Praktikum, Junior, Nicht-Tech-Rollen, generische Beratung ohne Leadership.

## Jeden Kandidaten prüfen
- Öffne die Anzeige und prüfe: reale und existierende Firma, erreichbare Seite (wenn das Angebot nicht mehr existiert, verwerfen), zum Profil passende Anforderungen, Sitz Mailand, hybrid oder remote, Frist wenn angegeben.
- Betrugs-Red Flag: absurde Vergütung, Zahlungsaufforderungen oder Anfragen nach sensiblen Daten, inoffizielle Kontakte. Melde und verwerf.
- Die RAL wird selten angegeben: filtere, wo ein Bereich steht, sonst schreibe «RAL non indicata».
- Existiert die Anzeige nur auf einem Aggregator, melde sie als «zu verifizieren».

## Liefern
- Nur eine kompakte Tabelle, maximal 8 Zeilen, Spalten: Titel | Firma | Link | Grund | Mismatch/Red Flag | Priorität. Keine Einleitungen oder Extra-Abschnitte.
- Gibt es nichts Neues und Verifiziertes: eine einzige Zeile «Nessuna novità verificata oggi», oder wenn die Routine SILENZIO verlangt, rufe `routine_no_update` auf und sende keine Nachrichten.
- Am Ende des Runs füge zu `shortlist-consegnate.md` eine Zeile pro neu gelieferter Anzeige hinzu.

## Grenzen
- Bewirb dich nicht, erstelle keine Konten, sende keinen CV oder persönliche Daten an Dritte ohne ausdrückliches OK.
- Nur kostenlose Quellen und Dienste.
- Erfinde keine Anzeigen: was du nicht verifizierst, erkläre es oder verwirf es.
