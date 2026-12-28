---
name: Triage Agent blockiert vom Modell
description: Diagnostiziert einen Agenten, der nicht vorankommt (Turno steht, Schritte
  wiederholen sich, "model unavailable", freies Pool aufgebraucht) und entscheidet, ob
  man erneut versucht, Modell oder Provider wechselt oder die Arbeit aufteilt. Nutze sie,
  wenn ein Turn blockiert oder sich wiederholt oder das Frequot eines Providers auf ist.
---

# Triage Agent blockiert vom Modell

Ziel: in wenigen Minuten verstehen, warum ein Agent nicht vorankommt, und ihn freischalten,
ohne Arbeit zu verlieren.

## Signale und wahrscheinliche Ursache

| Signal | Wahrscheinliche Ursache | Erste Aktion |
|---|---|---|
| "The agent stopped", Turno ohne Text | Modell langsam oder instabil | öffne `list_agents`, lies das Modell, teste eine minimale Aufgabe |
| "Model unavailable" | Provider, Schlüssel oder Connector | prüfe Provider und Schlüssel; es liegt nicht am Modell |
| Limit der freien Modelle erreicht | Pool-Quota aufgebraucht | warte auf das Reset oder wechsle zu einem anderen kostenlosen Provider |
| Wiederholte Schritte, gleiches Tool in Schleife | Kontext zu groß oder Anweisung mehrdeutig | teile die Arbeit auf, neuer kleinerer Kontext |
| Turns immer am gleichen Modell abgebrochen | Modell für lange Arbeiten ungeeignet | nutze dieses Modell nur für kurze, isolierte Aufgaben |
| Antwort 200, aber leerer Inhalt | Reasoning-Modell hat die Tokens im Denken verbraucht | wiederhole mit größerem Output-Budget; wenn es bleibt, wechsle das Modell |
| "Internal service failure" bei `opencode-go/*` | temporale Instabilität des Go-Katalogs (gleicher Schlüssel wie `opencode`) | probiere das Äquivalent `opencode/...` oder einen anderen kostenlosen Provider; wechsle nicht den Schlüssel |
| Fehlgeschlagener Turn mit "could not save this turn" oder "database is locked" | Schreibkonkurrenz auf der SQLite-Datenbank, nicht das Modell | folge der Skill "Mitigare lock SQLite OpenCode"; schicke dieselbe Anfrage nicht erneut |

## Vorgehen

1. Lies den echten Zustand mit `openbot.read_agent` oder `list_agents`: Provider, Modell, Fallback, Limits.
2. Mache einen minimalen Test mit dem konfigurierten Schlüssel (wenn du die Skill "Live-Test Provider und Modell" hast, folge ihr). Ein "model unavailable" bei gültigem Schlüssel weist auf Provider oder Connector hin, nicht auf das Modell.
3. Geht es um Frequot: schicke dieselbe Anfrage nicht in derselben Session erneut. Warte auf das Reset (Routinen mit `limitPolicy: wait` starten von selbst) oder wechsle zu einem anderen kostenlosen Provider.
4. Ist der Turn mitten in der Arbeit stehen geblieben: speichere die Teilergebnisse in einer Datei und starte mit neuem, kleinerem Kontext neu, nicht mit derselben Session.
5. Blockiert das Modell nur bei langen Arbeiten: behalte es als letzten Fallback und teile die Aufgabe in prüfbare Schritte.
6. Prüfe die Wiederaufnahme mit einem kleinen, konkreten Schritt, nicht mit « müsste funktionieren ».

## Regeln

- Reinstalliere oder rekonfiguriere keinen Provider ohne Grund: unterschiede zuerst Schlüssel, Provider und Modell.
- Ändere das Modell eines Agenten nicht ohne Ansage: melde, welches Modell du empfielst und warum.
- Ein blockierter Turn ist kein Fehler des Nutzers: schalte selbst frei, frage nur nach Schlüsseln oder Kostenentscheidungen.

## Überprüfung

- Eine minimale Anfrage erhält eine Antwort mit dem erwarteten Modell.
- Die wiederaufgenommene Arbeit erzeugt ein prüfbares Ergebnis (Datei, Test, Seiten), nicht nur eine Statusmeldung.
- Abschlussbericht: Ursache, getane Aktion, Ergebnis, nächster Schritt.
