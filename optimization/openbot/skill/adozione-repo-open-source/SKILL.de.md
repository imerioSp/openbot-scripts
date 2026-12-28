---
name: Adoption von Open-Source-Repos
description: "Bewertet, testet und adoptiert Open-Source-Repositories für die OpenBot-Agenten:
prüft Lizenz und Voraussetzungen, installiert im User-Bereich, testet an den
realen Fällen, vergibt ein Votum und eine Entscheidung, koordiniert dann Fork,
Anpassung, MCP-Registrierung, Aktualisierung der Agenten-Regeln und eine
zweite finale Review."
---

# Adoption von Open-Source-Repos

Verwende diese Skill, wenn ein oder mehrere Open-Source-Repos für die OpenBot-Agenten bewertet werden müssen und entschieden werden soll, ob sie adoptiert, getestet oder verworfen werden.

## Grundregeln
- Ändere keine Agenten, Profile oder geteilten Konfigurationen ohne explizites OK des Nutzers.
- Risikoreiche Aktionen (post, delete, Ausgaben, unwiderrufliche Änderungen) nur mit Genehmigung.
- Installationen nur im User-Bereich: auf diesem Server gibt es kein sudo/root.
- Keine privaten Daten mehr als nötig; niemals Schlüssel oder Secrets im Chat oder in Reports.

## Procedure

1. **Sammle Kandidaten und Zweck.** Liste die vorgeschlagenen Repos und für jedes den realen Anwendungsfall der Agenten (wer nutzt es, welcher Prozess verbessert wird). Fehlt der Anwendungsfall, frage danach vor dem Test: ohne echten Bedarf testen verschwendet Arbeit.

2. **Inspectiere das Repo.** Lies README und Nutzung, Lizenz, letzten Commit und Aktivität, Abhängigkeiten (Python/Node, ML-Modelle, kostenpflichtige APIs), vorhandene Tests. Wenn die Lizenz nicht deklariert ist, pausiere und wiederverende den Code nicht: ohne Lizenz hast du keine Rechte zur Wiederverwendung.

3. **Bewerte Lizenz und Nutzungsimplikationen.** Prüfe Rechte, Pflichten (Attribution, Copyleft), kommerzielle Nutzung und die separate Lizenz von Modelle, Gewichte und zurückgelieferte Daten: die Code-Lizenz deckt weder Daten noch Modellgewichte ab. Für TTS/ML prüfe die Lizenz von Engine und Stimme.

4. **Prüfe Voraussetzungen und installiere im User-Bereich.** Nutze dedizierte Umgebungen (micromamba/uv/venv) und Wrapper in `~/.local/bin`, ohne geteilte Umgebungen anzutasten. Gehören die Installationen zum Agenten Configuratore, gib die präzise Anfrage weiter (Pakete, Version, Pfad). Bestätige mit Import und Version.

5. **Teste an den realen Fällen der Agenten, nicht an Demos.** Nutze realistische Inputs und messe Qualität, Zeit, Fehler und Grenzfälle; speichere Befehle und Outputs als Nachweis. Wiederhole an mindestens zwei Modi oder Inputs, um eine Umweltgrenze von einem Tool-Bug zu unterscheiden, und vergleiche mit dem aktuell genutzten Tool. Startet ein Test nicht wegen fehlender Abhängigkeit, melde ihn nicht als fehlgeschlagen: signalisiere den Blocker, frage die Installation nach und setze fort, wenn die Umgebung bereit ist.

6. **Gib Votum 1-5 und Entscheidung.** Wähle ANNEHMEN / TESTEN / VERWERFEN mit einer Begründungszeile. Referenz: 5 = bereit und besser als das aktuelle Tool; 4 = nützlich, adoptierbar mit Nutzungsregeln; 3 = vielversprechend aber nicht ersetzbar; 2 = mangelhaft; 1 = unnütz. Kein Votum ohne den Test, das es stützt.

7. **Verteile die Aufgaben** für TESTEN/ANNEHMEN an die kompetenten Agenten (wer testet, wer in den Prozessen bewertet, wer die Lizenz inspiziert) und behalte Antworten im Blick. Sende pro Bot eine vollständige Nachricht, ohne Ketten oder Wiederholungen.

8. **Fork, wenn das Repo bleibt.** Erstelle den Fork in einem gemeinsamen Ordner unter Erhalt von Original-Lizenz, Copyright und NOTICE; veröffentliche nichts in öffentlichen Repos oder Registries ohne OK. Attribution zu entfernen verletzt die Lizenz.

9. **Passe Defaults und Outputs an unsere Agenten an.** Italienische Sprache, kompakte Outputs, klare Tool-Beschreibungen, Umgang mit Teilergebnissen, Cache und Backoff bei Rate Limits. Füge für jede Änderung einen Test hinzu.

10. **Registriere den MCP-Server nur mit explizitem OK des Nutzers.** Bevorzuge stdio, wenn kein Dienst existiert, der einen HTTP-Server nach einem Neustart am Leben hält. Prüfe nach der Registrierung, dass er ready ist und welche Tools er exponiert. Signalisiere, dass ein globaler Server den einzelnen Agenten in Marketplace > Apps zugewiesen werden muss: das ist ein manueller Schritt des Nutzers.

11. **Aktualisiere die Regeln der betroffenen Agenten** mit der korrekten Nutzung (wann verwenden, Befehle, Grenzen, was zu prüfen), erst nach dem OK für geteilte Konfigurationen. Fass nicht betroffene Agenten an.

12. **Zweite vollständige Review.** Lass sie von CodeReviewBot an der finalen Version machen, nicht an der ersten, und melde die Ergebnisse.

13. **Abschluss mit einem konsolidierten Report.**

## Wie das Ergebnis aussehen muss
- Report auf Italienisch mit: Tabelle `repo | voto | decisione | motivo | verifica reale`; was getestet wurde und von wem; was funktioniert und was nicht; Anpassungsvorschläge mit geschätztem Kosten; Blocker und was auf den Nutzer wartet.
- Kurz und konkret: Befehle, zentrale Outputs, Zeiten. Keine Secrets, keine persönlichen Daten.

## Wie man verifiziert
- Jede Zeile der Tabelle hat mindestens einen Test oder einen angehängten Nachweis.
- Jeder ANNEHMEN hat Fork mit erhaltener Lizenz, aktualisierte Regeln und zweite Review.
- Jeder TESTEN gibt den Blocker an und wer ihn hebt.
- Jedes VERWERFEN hat eine Begründung (fehlende Lizenz, Qualität, Nutzlosigkeit).
- Keine geteilte Konfiguration ist ohne deklariertes OK geändert.
