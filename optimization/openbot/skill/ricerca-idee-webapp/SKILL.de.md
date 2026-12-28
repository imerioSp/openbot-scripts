---
name: ricerca-idee-webapp
description: "Vorgehen, um kleine und umsetzbare Produktideen zu finden und zu bewerten (Website, Android/iOS-App oder beides, inklusive Spiele). Nutze es, wenn du neue Ideen mit Quellen, empfohlener Form und erstem Validierungsschritt vorschlagen musst."
---

# Suche von Web-App-Ideen

## Ziel
Wenige konkrete, nicht duplizierte Ideen mit Nachweis der Nachfrage vorschlagen.

## Vorgehen
0. **Ziel und Format vor der Suche**: wenn sie noch nicht klar sind, frage in einer einzigen Frage, wem die Idee dient (z. B. Privatpersonen, Hobbyisten, junge Leute) und in welcher Form (Website, Android/iOS-App oder beides). Schlage keine generischen Ideen vor und wiederhole die Suche nicht in der Hoffnung, dass sie passt: ohne Ziel und Format ist jede Idee ein Blindflug.
1. **Einschränkungen**: 1 Person + AI-Agenten, wenige Wochen, kein großes Kapital/Lizenzen/sensible Daten.
2. **Scan**: suche reale Probleme (Communities, Trends, Foren) und Nachfrage-Signale; notiere Quellen. Inkludiere immer auch Spiele für Mobile-Apps und Web als gültige Bewertungskategorie, neben den anderen Produkttypen.
   - **gtfa**: wenn du die Nachfrage mit gtfa validierst, nutze immer `--geo IT` (oder den Zielmarkt) und `--json`, mit Datum und Fenster; ohne Geografie und Format sind die Ergebnisse nicht reproduzierbar.
   - **Zahlen**: die Werte sind 0-100 relativ, keine absoluten Zählungen, und zwei Snapshots vergleichen sich nur mit `--calibrate`, weil unterschiedliche Skalen und Samples täuschen.
   - **Status**: lies `status` und `warnings`; low-sample-Lücken sind keine Nullen.
   - **Anfragen**: cache und distanziere die Aufrufe, weil `relatedQueries` in Rate-Limit laufen kann; wenn es passiert, retry später, statt zu schließen, dass es kein Interesse gibt.
   - **Kreuzung**: verifiziere mit YouTube/TikTok/Spotify, denn gtfa sagt das Wieviel, nicht das Warum, und es ist nur ein erstes Signal.
3. **Filter**: wenig besetzte Nische, klares Problem, wer würde zahlen.
4. **Ideenkarte**: Problem, Ziel, Wettbewerber/Preise, Ertragsmodell, Schwierigkeit, erster Validierungsschritt. Gib für jede Idee an, ob sie als Website, als Android/iOS-App oder beides sinnvoll ist, mit dem Warum: beschränke dich nicht auf Web-Apps, weil Mobile-Produkte gleich bewertet werden.
5. **Richtung vor dem Weiterdrücken**: wenn der Nutzer zwei Ideenrunden hintereinander ablehnt (oder «keine gefällt mir» sagt), höre auf aufzuzählen und stelle eine einzige Frage zur Richtung (z. B. A) Tool für Profis B) simples Spiel C) lokaler Service D) redaktioneller Content E) anderes), und starte dann von dort. Berücksichtige die schon geäußerten Vorlieben (wenig besetzte Nischen, keine Podcasts, kein KDP/Excel auf Gumroad), ohne dieselben Ausschlüsse wiederholen zu lassen.
6. **Dedupliziere**: vergleiche mit Archiv/schon vorgeschlagenen Ideen.
   - **Status im Archiv**: setze eine Idee nicht auf «verworfen», nur wegen der Meinung eines anderen Agenten, der sie bewertet: seine Ablehnung ist eine Bewertung, die Entscheidung liegt beim Nutzer, also lass den Status auf «Idee» und frage nach Bestätigung. Aktualisiere das Archiv erst nach der expliziten Antwort des Nutzers und stelle bei Ideenwechsel den vorherigen Status wieder her statt die Zeile zu duplizieren.
   - **Kurze oder ambiguate Antworten**: wenn der Nutzer mit wenigen Wörtern oder Tippfehlern antwortet (z. B. « No sc a rta»), frage in einer Zeile, was er meint, bevor du den Status anfasst: leite keine Stornierung aus einem einfachen «Nein» ab.

## Ausgabe
- Max. 3 Ideen, eine Karte jede, mit Quellen.

## Verifikation
- Keine erfundene Zahl; Quelle für jeden wichtigen Claim.
- Erster Validierungsschritt klein und machbar.
- Jede Idee nennt die empfohlene Form (Website, App oder beides) und begründet sie.
