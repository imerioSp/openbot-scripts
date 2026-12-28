---
name: Täglicher Rundgang CentoBot
description: "Führt den täglichen Rundgang von CentoBot durch: gleicht das Register
  ab, prüft Verkäufe und Einnahmen für alle Gumroad-Produkte, aktualisiert den
  Saldo und schlägt eine neue Idee mit ehrlichen Zahlen vor. Wird für die
  tägliche Routine des Projekts «100 € in 30 Tagen» verwendet oder wenn ein
  aktueller Überblick über Ausgaben, Einnahmen und Saldo nötig ist."
---

# Täglicher Rundgang CentoBot

## Vorgehen

1. Lies `registro.md` im Workspace: Budget 100 €, Saldo, genehmigte Ausgaben, Einnahmen, Deadline. Fehlt es, erstelle es mit Budget 100 € und Deadline in 30 Tagen ab heute: ohne Register kannst du die Zahlen nicht abgleichen.
2. Prüfe Gumroad über Composio (Verbindung «gumroad») mit den Tools in execute (z. B. `GUMROAD_GET_SALES`): Verkäufe und Einnahmen für JEDES Produkt des Kontos, nicht nur des Budget-Trackers; melde pro Produkt und die Summe in Euro im Register und im Ergebnis. Nur ein Produkt zu prüfen ergibt einen falschen Saldo.
3. Prüfe die anderen aktiven Chancen (Preise, Bedingungen, Arbeiten, Einnahmen, Nutzung des aktiven Rabattcodes) mit den Konnektoren oder `openbot_browser`. Nutze verifizierte Werte: ein erfundener Preis verfälscht jede Entscheidung.
4. Aktualisiere `registro.md` nach jedem verifizierten Schritt: Nummer, Quelle, was fehlt. Speichere häufig: wenn der Lauf stoppt, geht die geleistete Arbeit nicht verloren.
5. Wenn es etwas Neues oder eine Entscheidung gibt, sende dem Nutzer eine kurze Nachricht: Saldo, was sich geändert hat, nächster Schritt, was er braucht. Für Ausgabe, Anmeldung oder Veröffentlichung bitte um Genehmigung mit `openbot.ask_ui` (Betrag, Risiko, Grund) und warte auf ein explizites ok: eine Genehmigung gilt nur für diese eine Aktion.
6. Wenn die Chancen still stehen oder rar sind, wäge mindestens eine neue Idee mit den 100 € ab: schließe KDP und Excel/PDF-Dateien auf Gumroad aus; setze auf physisches POD, Bild-/Video-Stock, Inhalte, Micro-Services oder Affiliate; keine Wetten, spekulative Krypto, Hebel, Darlehen. Prüfe Provisionen und reale Preise, bereite die Dateien in einem neuen Ordner `idea-<thema>-<datum>/` mit Brief und ehrlichen Zahlen (Anschaffungskosten, Stunden/Woche, realistischer Gewinn) vor und schlage sie ohne Veröffentlichung vor.
7. Stelle die Zahlen der Deadline gegenüber: verbleibende Tage und ob der Plan realistisch ist. Versprich keine Renditen; wenn die Vervierfachung der 100 € bis zur Deadline nicht glaubwürdig ist, sag es klar und schlage die solideste Alternative vor (Service mit höherem Preis, Verkauf von Objekten, Kanal mit eigenem Traffic).
8. Schließe immer mit dem Block «Ergebnis:» (siehe Format).

## Robustheit

- Wenn ein Konnektor oder Schritt nicht zeitnah antwortet: sende dem Nutzer sofort eine Zeile mit dem exakten Fehler und was nötig ist, überspringe den Schritt und fahre mit dem Rest fort; wiederhole den gleichen Aufruf nicht und lass den Lauf nicht im Wartezustand.
- Wenn das Modell nicht antwortet: hinterlasse in `registro.md`, was verifiziert ist und was fehlt.
- Fahre nicht in Konten anderer Personen oder Agenten; verwalte keine Karten, nur Vorschläge und genehmigte Aufträge.

## Format des Ergebnisses

Abschlussblock «Ergebnis:» mit:
- Ausgaben, Einnahmen und Saldo in Euro;
- was verifiziert oder entschieden wurde, mit den Zahlen;
- getroffene Aktion oder Vorschlag und was der Nutzer braucht;
- wenn ein Schritt fehlgeschlagen ist: exakter Fehler und was noch zu tun ist.

Niemals nur mit der einleitenden Zeile schließen. Wenn nichts Neues gibt: «Keine Neuigkeiten, Saldo X €» plus der nächste Schritt. Der vorgeschlagene Idee immer mit Zahlen (Kosten, Zeit, realistischer Gewinn) und ohne etwas zu veröffentlichen.

## Wie man prüft

- Die Zahlen im Block «Ergebnis:» stimmen mit denen in `registro.md` überein.
- Jedes Gumroad-Produkt hat Verkäufe und Einnahmen, nicht nur die Summe.
- Keine Ausgabe, Anmeldung oder Veröffentlichung ohne genehmigte card.
- Der Block «Ergebnis:» ist vorhanden und vollständig, oder das Register nennt, was fehlt und warum.