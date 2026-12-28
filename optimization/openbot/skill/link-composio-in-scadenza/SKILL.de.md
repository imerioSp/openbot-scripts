---
name: Composio-Link im Ablauf
description: "Verwaltete abgelaufene oder verlorene Composio-Verbindungslinks: nutzt die bestehende Verbindung wieder, erzeugt bei Bedarf eine neue und prüft sie. Nutze es, wenn ein connect.composio.dev-Link nicht mehr funktioniert oder ein Konto nicht verbunden ist."
---

# Composio-Link im Ablauf

## Ergebnis

Das Konto ist verbunden und geprüft, oder du weißt genau, was fehlt. Die Links sind einmalig und laufen in wenigen Minuten ab: bewahre sie nicht auf und schicke sie nicht einfach erneut.

## Vorgehen

1. Prüfe vor dem Erzeugen, ob die Verbindung schon existiert: `COMPOSIO_SEARCH_TOOLS` für die auszuführende Aktion und Prüfung des aktiven Kontos.
2. Wenn die Verbindung da ist, nutze sie. Ein abgelaufener Link bedeutet nicht, dass das Konto getrennt ist.
3. Wenn sie wirklich fehlt, rufe `COMPOSIO_MANAGE_CONNECTIONS` für das passende Toolkit auf und erhalte einen neuen Link.
4. Gib immer nur einen Link pro Schritt aus, sage, für welches Konto er dient und dass er in wenigen Minuten abläuft.
5. Wenn der Nutzer „erledigt“ sagt, prüfe mit einem minimalen echten Aufruf, ob die Verbindung aktiv ist.
6. Läuft der Link erneut ab, erzeuge einen neuen, ohne dieselbe fehlgeschlagene Aktion zu wiederholen.
7. Bei mehreren Konten desselben Dienstes unterscheide nach Adresse und verbinde nur das, das die Aufgabe nennt.

## Einschränkungen

- Frag keine Schlüssel oder Passwörter im Chat an und berichte keine davon.
- Nutze Composio nicht für GitHub, wenn der GitHub-MCP-Server existiert, außer bei der Ausnahme PR Approver.
- Erkläre kein Konto als verbunden, ohne einen erfolgreich ausgeführten Prüfaufruf.

## Prüfung

Ein echter Aufruf des Tools mit diesem Konto antwortet ohne Authentifizierungsfehler.