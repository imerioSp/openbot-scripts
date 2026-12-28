---
name: Live-Test Provider und Modell
description: "Prüft in wenigen Minuten, ob ein Provider oder AI-Modell wirklich mit dem
  konfigurierten Schlüssel antwortet: Schlüssel vorhanden, echter minimaler Aufruf,
  Kontrolle der Antwort und des Modellnamens, Umgang mit anomalen Modell-IDs im
  Katalog und Bericht mit Ergebnis. Nutze sie, wenn du Modell oder Provider wechselst,
  ein Schlüssel verdächtig ist, ein Agent blockiert oder der Katalog seltsame
  Modell-IDs zeigt."
---

# Live-Test Provider und Modell

## Ziel

Schnell drei Fälle unterscheiden: fehlender oder falscher Schlüssel, korrekter Provider
aber falsches oder fehlerhaftes Modell, oder alles funktioniert. Keine theoretischen
Tests: ein echter minimaler Aufruf.

## Workflow

1. **Identifiziere die erwartete Konfiguration**
   - Exakter Provider, exakte Modell-ID (mit ggf. Variante), verbundener Account.
   - Achtung bei ähnlichen Namen: ein Provider kann Modelle mit anderem Präfix hosten. Prüfe die ID im Katalog (`openbot.list_models`) vor dem Test.
   - **Anomale IDs im Katalog**: erscheint eine ID korrupt (verändertes Präfix, seltsame Zeichen), korrigiere die Daten nicht sofort. Teste im Runtime beide Formen: sie erreichen oft dasselbe Modell und es ist nur ein Anzeige-Bug.
   - **Korrektur**: in Server settings > Providers änderst du nur die ID, die der Runtime nicht auflöst, etwa einen abgeschnittenen Namen ohne ein Zeichen. Lass alle anderen IDs unverändert, auch wenn der Katalog sie schlecht anzeigt.

2. **Prüfe den Schlüssel**
   - Schlüssel und Accounts liest du aus dem OpenBot Vault oder den konfigurierten Providern (`openbot.list_api_keys`), nie aus dem Chat oder Textdateien.
   - Gib den Schlüssel niemals aus, auch nicht teilweise: melde nur vorhanden/nicht vorhanden und den Account.

3. **Echter minimaler Aufruf**
   - Ein sehr kurzer Prompt (« antworte nur mit OK») auf dem angegebenen Modell.
   - Notiere: Latenz, Antwort, ggf. vollständiger Textfehler (401/403 = Schlüssel; 404 = Modell oder Base URL; 429 = Limit/Quota; Timeout = Netz).
   - Prüfe auch den Inhalt: ein 200 mit leerer Antwort (Reasoning verbraucht alle Tokens) ist ein praktischer Misserfolg, kein OK.
   - Gibt es einen Listing-Endpoint des Providers, prüfe, ob das Modell dort erscheint.

4. **Test des Anwendungsfalls**
   - Ein zweiter kleiner, aber typischer Aufruf (z. B. ein Tool-Call oder strukturiertes JSON) nur, wenn das Modell dafür gebraucht wird.
   - Prüfe, dass die Antwort vom richtigen Modell kommt: manche Gateways mappen still auf einen Default.

5. **Bericht**
   - Ergebnis: OK / Schlüssel / Modell / Quota / Netz.
   - Provider, Modell, Account, Latenz.
   - Bei Fehlschlag: die exakte Fehlermeldung und der vorgeschlagene Fix (neuer Schlüssel, anderes Modell, anderer Provider, in Server settings > Providers zu korrigierende ID).
   - Bei Erfolg: ob es ein guter Primärkandidat oder nur Fallback ist.
   - Zeigt der Katalog eine anomaly ID, der Runtime antwortet aber mit beiden Formen, melde es als Anzeige-Bug: schlage keine Datenänderungen vor.

## Regeln

- Teste nie gegen externe Dienste mit Nebeneffekten: nur Lese- oder minimale Generierungsauftrufe.
- Klebe keine Schlüssel in Befehle, Logs oder Berichte.
- Ist der Provider am Limit des Free-Pools, sage es: ein « fehlgeschlagener » Test wegen Quota heißt nicht, der Schlüssel ist kaputt. Auch ein "free"-Modell kann mit 429 auf Tageslimit oder erschöpfte Quota antworten.
- Stelle bei Reasoning-Modellen im Test ein ausreichendes Output-Budget ein: sonst kann das Modell alle Tokens im Reasoning verbrauchen und leeren Inhalt zurückgeben.
- Ändere die Provider-Konfiguration nicht ohne ausdrückliche Bestätigung: korrigiere in Server settings > Providers nur die ID, die der Runtime nicht auflöst.

## Erfolgsprüfung

Es gibt einen echten erfolgreichen Aufruf auf dem angegebenen Modell, oder einen
reproduzierten Fehler mit exakter Ursache und vorgeschlagenem Fix.
