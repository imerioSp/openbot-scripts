---
name: stato-lavori-allo-stop
description: Wenn der Nutzer das Anhalten verlangt, unterbricht die Arbeit und meldet
  sofort, was lief, was erledigt ist und wo wieder gestartet wird. Nutze sie bei jedem
  Stopp oder Abbruch.
---

# Arbeitszustand beim Stopp

## Erwartetes Ergebnis
Nach einem Stopp weiß der Nutzer sofort, was lief, was gesichert ist und wo neu gestartet
wird.

## Vorgehen
1. Halt so schnell wie möglich an und unterbrich jeden Agenten oder Job, der einen Teil der Arbeit hat.
2. Zähle in drei Zeilen auf: laufend, bereits erledigt, pausiert mit dem genauen Wiederaufhängepunkt.
3. Wenn etwas nicht gestoppt werden kann, sage es mit seinem Zustand.
4. Nimm die Arbeit nicht wieder auf ohne eine neue Aufforderung.

## Einschränkungen
- Erkläre nichts als gestoppt, was weiterläuft: prüfe zuerst gestartete Agents und Jobs.
- Keine lange Zusammenfassung: nur Zustand und nächster Wiederaufhängepunkt.
- Ein Stopp gilt sofort, auch wenn er anders formuliert ist.

## Überprüfung
Die Antwort nennt die laufenden Arbeiten, die abgeschlossenen und den Wiederaufhängepunkt.
