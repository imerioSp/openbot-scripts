---
name: IndexNow für statische Website
description: Aktiviert IndexNow auf einer statischen Website mit öffentlicher Schlüsseldatei, einem Skript, das nur neue oder geänderte URLs sendet, und CI-Schritten nach dem Deploy. Nutze sie, wenn du bei jeder Veröffentlichung Bing oder andere Suchmaschinen benachrichtigen musst.
example-prompt: Aktiviere IndexNow auf der statischen Website und prüfe, dass der Schlüssel ausgeliefert wird und das Senden funktioniert.
---

# IndexNow für statische Website

Ergebnis: die Website liefert `https://<host>/<schlüssel>.txt` aus und benachrichtigt bei jedem Deploy nur die neuen oder geänderten URLs; ein zweiter Lauf ohne Änderungen sendet nichts.

## 1. Finde die statische Wurzel und das Deploy

- Finde das Verzeichnis, das tatsächlich im Deploy endet (z. B. `public/` von Astro/Vite, `dist/` des Builds) und das Workflow, das veröffentlicht.
- Der Schlüssel muss in der ausgelieferten Wurzel liegen: eine Datei in `src/` wird nicht veröffentlicht.
- Regel: benachrichtige keine Preview- oder noindex-URLs, sie verbrauchen Kontingent, ohne indexiert werden zu können.

## 2. Erzeuge den Schlüssel und die Datei

- 32-128 Hexadezimale Zeichen: `openssl rand -hex 32`.
- Erstelle `<statische-wurzel>/<schlüssel>.txt` mit nur dem Schlüssel.
- Regel: der Schlüssel ist per Definition öffentlich; behandle ihn nicht als Geheimnis und erfinde keine Token oder Zugangsdaten.

## 3. Schreibe das Sendeskript

Erstelle `scripts/indexnow.mjs`, das:

1. die URLs aus der Sitemap des Builds liest (oder aus der Liste der veröffentlichten Seiten);
2. den gespeicherten Zustand lädt (`.indexnow-state.json`, Mappe URL -> Hash oder Zeitstempel);
3. vergleicht und nur neue URLs oder solche mit geändertem Inhalt behält;
4. wenn die Liste leer ist, ohne API-Aufruf endet;
5. sonst einen POST an `https://api.indexnow.org/indexnow` mit Header `Content-Type: application/json; charset=utf-8` und Body `{ host, key, keyLocation, urlList }` sends;
6. den aktualisierten Zustand erst nach einer 200/202-Antwort speichert.

- `host` ist die Domain ohne Schema und ohne Pfad; `keyLocation` ist die absolute HTTPS-URL der Schlüsseldatei; `urlList` enthält absolute URLs.
- Regel: sende nicht jedes Mal alle URLs, sonst ist der Vergleich nutzlos und der Motor erhält nur Rauschen.
- Regel: speichere den Zustand nicht, wenn die API fehlschlägt, sonst werden verlorene URLs nie wieder gesendet.

## 4. Füge den CI-Schritt nach dem Deploy hinzu

- Im Produktions-Job nach dem Deploy: stelle den Zustand aus dem Cache mit `key: indexnow-state-${{ github.run_id }}` und `restore-keys: indexnow-state-` wieder her, führe das Skript aus und speichere dann den Cache mit demselben key.
- Regel: ein eindeutiger key pro Lauf plus ein Präfix in `restore-keys` ist nötig, weil ein vorhandener Cache nicht überschreibbar ist.
- Regel: der Schritt läuft nur in Produktion, nie auf Previews.

## 5. Prüfung

- `curl -s https://<host>/<schlüssel>.txt` liefert den Schlüssel und die Antwort ist 200.
- Führe das Skript aus: die API antwortet 200/202.
- Führe erneut ohne Änderungen aus: es darf keine Anfrage starten.
- Regel: 200/202 bestätigt das Senden, nicht die Indexierung; der Motor kann trotzdem entscheiden, nicht zu indexieren.