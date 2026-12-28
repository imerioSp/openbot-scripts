---
name: Verteilung der Zeitpläne der Agenten-Routinen
description: Verteilt die Zeitpläne der Agenten-Routinen neu, um Konflikte zu
  vermeiden, und stellt sicher, dass zwischen zwei Starts mindestens 15 Minuten
  liegen. Nutze sie, wenn der Nutzer bittet, die Zeitpläne der Routinen zu
  ordnen, zu prüfen oder neu zu planen.
---

# Verteilung der Zeitpläne der Agenten-Routinen

## Vorgehen

1. **Sammle alle Routinen aller Agenten**: Lies für jede den Namen, den Agenten, den Status (aktiv oder pausiert), den Planungsausdruck und die Zeitzone. Nutze die Routine-Tools des Harness zum Lesen und Ändern; wenn ein Datum fehlt, frage danach, anstatt es anzunehmen.
2. **Normalisiere die Zeitpläne in einer einzigen Zeitzone** (Europe/Rome), bevor du sie vergleichst. Regel: rechne die deklarierten Routinen in UTC um, sonst erzeugst du falsche Konflikte oder übersiehst echte.
3. **Simuliere die nächsten 60 Tage** und berechne jeden Startzeitpunkt. Regel: beachte die echte Verankerung jeder Routine (wöchentlich, an Werktagen, monatlich, alle N Tage), denn nur die wöchentliche Wiederholung anzunehmen verfälscht die Simulation monatlicher Routinen.
4. **Ordne die Starts im Zeitverlauf und erkenne Konflikte**: Paare, die mit weniger als 15 Minuten Abstand starten. Regel: Die Schwelle bezieht sich auf die Startzeitpunkte; wenn der Nutzer den Abstand zwischen dem Ende einer Routine und dem Beginn der anderen meint, frage vorher nach, bevor du weitermachst.
5. **Verschiebe nur die Routinen im Konflikt**: Wähle den nächstgelegenen freien Slot und behalte Frequenz, Tag und Tageszeit (Vormittag, Nachmittag, Abend, Nacht) bei. Regel: Überschreibe keine Routinen, die bereits mindestens 15 Minuten auseinanderliegen, denn eine unnötige Änderung erhöht das Risiko neuer Konflikte.
6. **Lasse pausierte Routinen unverändert**. Regel: Eine pausierte Routine belegt keinen Slot, soll aber auch ohne Aufforderung nicht verschoben werden.
7. **Wende eine Verschiebung pro Schritt an und simuliere nach jeder Änderung neu**. Regel: Das Verschieben einer Routine kann einen neuen Konflikt erzeugen, deshalb muss die Überprüfung auf dem gesamte aktualisierten Set erneut erfolgen.
8. **Überprüfe die 60 Tage erneut** nach der letzten Änderung: Mindestabstand mindestens 15 Minuten und null Konflikte.
9. **Melde eine einzige Nachricht im Chat**, nur mit den geänderten Routinen (Agent, Routine, von → zu), der Anzahl unveränderter Routinen und der pausierten sowie dem stärksten Tag mit der maximalen Anzahl Starts.

## Entscheidungen

- Wenn der Nutzer zusätzlich eine regelmäßige Kontrolle verlangt, lege alle 30 Tage in einem freien Slot eine Kontrollroutine mit demselben Vorgehen an. Regel: Lege keine Kontrollroutine an, wenn es nicht ausdrücklich gewünscht wurde.
- Wenn im ursprünglichen Zeitfenster kein freier Slot existiert, schlage den nächstgelegenen Slot vor und warte auf Bestätigung, bevor du ihn anwendest.
- Ein ausdrücklicher Auftrag des Nutzers gilt als Bestätigung; für ungewollte Änderungen frage vorher nach der Zustimmung.

## Wie der Nutzer das Ergebnis will

- Deutsch, knapp, eine einzige Antwort: Tabelle nur der Änderungen im Format `Agente | Routine | Da → A`.
- Keine Liste der bereits in Ordnung liegenden Routinen und keine Details zum Ablauf.

## Wie man prüft

- Nochmals simulieren: Mindestabstand ≥ 15 Minuten und kein Paar unter der Schwelle.
- Vorher und nachher vergleichen: Für jede verschobene Routine sind Frequenz, Tag und Tageszeit unverändert.
- Die pausierten Routinen sind identisch wie zuvor; die Anzahl aktiver Routinen ändert sich nicht.
- Kein Zeitplan wurde in der falschen Zeitzone interpretiert.
- Wurde die regelmäßige Kontrollroutine angelegt, ist sie aktiv und in einem freien Slot.
