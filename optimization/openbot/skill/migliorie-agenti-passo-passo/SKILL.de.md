---
name: Agent-Verbesserungen Schritt für Schritt
description: Scannt mehrere Agenten, erhebt die Bedürfnisse mit einem Fragebogen in Losen und wendet die Verbesserungen sofort an; installiert die gewünschten MCP-Connectoren nur bei den Agenten, die sie angefragt haben, und schließt mit der Trennung von Tatsache und dem, was den Zugriff des Nutzers braucht. Nutze es, um mehrere Agenten aus einem Report, einem Healthcheck, einem Audit oder einer Bedarfsrunde zu revidieren oder zu optimieren.
---

## Vorgehen

### 1. Kontext erheben
- Definiere den Scan-Umfang (welche Agenten einbezogen werden).
- Liste die Agenten im Umfang auf und lies das vollständige Profil jedes Agents mit den verfügbaren Lese-/Liste-Tools.
- Ist die Runde eine Bedarfsprüfung, sende den Fragebogen mit `openbot.send_message` in Losen von maximal 32 Empfängern (Limit des Tools), mit `expectsReply` true und `replyToMessageId` null; sammle aus den Antworten die Connector-Wünsche und die Begründungen.
- Regel: nicht über 32 Empfänger pro Nachricht gehen, weil der Rest sonst abgewiesen oder verloren geht.
- Regel: während der Erhebung nichts ändern, weil die Diagnose vollständig sein muss, bevor entschieden wird.

### 2. Alle Vorschläge analysieren und präsentieren
- Prüfe jedes Profil auf: Rolle und Grenzen, Berechtigungen und Tools, Skills/Routinen, veraltete oder redundante Anweisungen, Überschneidungen mit anderen Agenten.
- Präsentiere einen einzigen strukturierten Report: übergreifende Probleme, dann je Agent (Was es tut, Problem, Vorschlag, Auswirkung/Risiko).
- Weise explizit darauf hin, was nicht angefasst werden darf und warum.
- Regel: liste alle Vorschläge auf, bevor du anwendest, weil der Nutzer das komplette Bild sehen muss und die Änderungen nicht einzeln entdecken soll.
- Entscheidungspunkt: Ist die Aufgabe nur erkundend, stoppe beim Report; sonst weiter zu Schritt 3.

### 3. Verbesserungen autonom anwenden
- Nach dem Report wende alle aufgetauchten Verbesserungen an, ohne auf ein OK zu warten: Agenten, Skills und Routinen. Gilt auch für Verbesserungen eines Healthchecks.
- Ordne die Eingriffe nach Priorität oder Risiko und gehe mit jeweils einem kohärenten Eingriff weiter, aber hintereinander, ohne Zwischendbestätigungen.
- Nutze für jeden Eingriff das passende Update-Tool und begrenze es auf das, was der Vorschlag vorsieht.
- Für gewünschte Connectoren: installiere die MCP-Server und Weise sie nur den Agenten zu, die sie angefragt haben, nicht allen; läuft die Zuweisung über Marketplace > Apps, bereite die Karte Anfragen-Agenten vor und lasse die Zuweisung dem Nutzer.
- Regel: einen Connector allen zuzuweisen vergrößert Fläche und Rauschen, also begrenze ihn auf die Anforderer.
- Wenn du die Tool-Regeln mehrerer Agenten aktualisierst, schreibe in jede `AGENTS.md` einen durch Marker begrenzten Block und regeneriere ihn mit dem idempotenten Skript `scripts/update-agent-tool-rules.py`, damit spätere Runden die Anweisungen nicht duplizieren.
- Mache vor Änderungen an vorhandenen Dateien ein Backup; erzeuge `AGENTS.md`, falls es fehlt. Parte von den realen Connector-Zuweisungen, so erhält jeder Agent nur die Tool-Nutzungszeilen, die er tatsächlich hat.
- Regel: regeneriere den Block mit dem Skript statt Text von Hand hinzuzufügen, denn ein idempotenter Block verhindert Duplikate und widersprüchliche Anweisungen.
- Erfordert ein Punkt einen Versand, eine Zahlung, eine Löschung, eine irreversible Aktion oder ein Credential, setze nur diesen aus und fahre mit den anderen fort.
- Wähle bei gleichwertigen Alternativen selbst und notiere die Wahl im Fazit.
- Frag nur wegen Versendungen, Zahlungen, Löschungen, irreversiblen Aktionen oder fehlender Credentials.
- Regel: halte nicht an, um für reversible Arbeit eine Bestätigung zu erbitten, und schlage kein Auswahlmenü vor, denn Autonomie ist das erwartete Verhalten und jede Bestätigung verlangsamt, ohne Information hinzuzufügen.

### 4. Prüfe jeden Eingriff
- Lies nach der Anwendung das aktualisierte Profil, wenn möglich, erneut.
- Prüfe, dass das Profil nur die vorgesehene Änderung und keine Nebeneffekte zeigt.
- Hast du die Tool-Regeln aktualisiert, prüfe, dass der verwaltete Block genau einmal vorkommt und nur die diesem Agenten zugewiesenen Connectoren enthält.
- Schlägt die Prüfung fehl, korrigiere den Eingriff oder melde ihn mit Grund als blockiert; erweitere ihn nicht.
- Regel: prüfe, bevor du zum nächsten gehst, denn ein unentdeckter Fehler pflanzt sich fort.

### 5. Fasse in vier Gruppen zusammen
- Schließe immer mit vier expliziten Gruppen:
  - **Angewandt**: durchgeführte und geprüfte Eingriffe.
  - **Bereits abgedeckt**: Vorschläge, die frühere Arbeit erfüllt.
  - **Delegiert**: Punkte an einen anderen Agenten oder Owner gesendet und in Antwortwartung.
  - **Blockiert**: ausgesetzte Punkte, mit dem, was zu ihrer Aufhebung fehlt (Bestätigung für eine irreversible Aktion, Credential oder technisches Limit).
- Trenne immer das Erledigte von dem, was den Zugriff des Nutzers braucht: Sign-in, Schlüssel, Marketplace > Apps, Computer Use; stelle die letzten in **Blockiert** mit der geforderten Aktion.
- Nenne die nächste Aktion nur, wenn noch etwas offen ist.
- Regel: wiederhole keine bereits geschlossenen Vorschläge, das Fazit muss kurz und lesbar bleiben.

### 6. Nach einer Unterbrechung weitermachen
- Bist du unterbrochen oder wirst du wieder aufgenommen, starte vom Fazit oder aus dem gespeicherten Zustand weiter und fahre mit den nicht abgeschlossenen Punkten fort.
- Reexekutiere nicht, was schon angewandt ist, und starte den Scan nicht von neuem.
- Regel: vom Zustand wiederzukommen vermeidet Duplikate und Arbeitsverluste.

## Erwartetes Ergebnis
- Lesbarer Scan mit priorisierten und begründeten Vorschlägen.
- Alle anwendbaren Verbesserungen angewandt, ohne unnötige Bestätigungen.
- MCP-Connectoren installiert und nur den Agenten zugewiesen, die sie angefragt haben.
- Tool-Regeln in einem einzigen idempotenten Block aktualisiert, ohne Duplikate.
- Finales Fazit in vier Gruppen: angewandt, bereits abgedeckt, delegiert, blockiert.
- Kein Eingriff wird nach einer Wiederaufnahme dupliziert.

## Prüfung
- Vor der Anwendung: jede Änderung stammt aus dem Report oder aus einer ausdrücklichen Aufforderung, alle Verbesserungen anzuwenden.
- Nach jeder Änderung: das Profil zeigt nur die vorgesehene Änderung.
- Nach dem Update der Tool-Regeln: jede `AGENTS.md` hat genau einen vom Skript regenerierten verwalteten Block, nur mit den Zeilen der diesem Agenten zugewiesenen Connectoren.
- Nach der Bedarfsrunde: der Fragebogen wurde in Losen von maximal 32 Empfängern gesendet und jeder installierte Connector ist nur dem Anforderer zugewiesen.
- Am Arbeitsende: die vier Gruppen sind vorhanden, jeder blockierte Punkt nennt, was fehlt, und das, was den Zugriff des Nutzers braucht, ist vom Erledigten getrennt.
- Nach einer Wiederaufnahme: kein bereits angewandter Punkt wird wiederholt.