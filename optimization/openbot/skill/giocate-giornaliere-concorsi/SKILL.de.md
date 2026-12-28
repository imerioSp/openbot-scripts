---
name: Tägliche Wettspiele Wettbewerbe
description: Führt die täglichen kostenlosen Wettspiele bei Wettbewerben mit dem persistenten OpenBot-Browser durch, ohne Käufe, behandelt CAPTCHA mit dem Browser-Takeover und Email-Bestätigungen und meldet die Ergebnisse im Chat. Nutze sie, wenn es Kalender oder Ziehungen gibt, die jeden Tag gespielt werden müssen.
---

## Verfahren

1. Öffne `openbot_browser` auf der persistenten Session und rufe die Zugangsdaten mit `list_logins` ab; melde dich mit `submit_secret` an. Schreibe niemals Passwörter, OTP oder sensible Daten in den Chat.
2. Lies die Teilnahmebedingungen des Wettbewerbs, falls verfügbar, um das Wettspiel-Limit und die Teilnahmevoraussetzungen zu kennen.
3. Öffne jede Site der täglichen Liste und prüfe, ob ein Wettspiel verfügbar ist: bei Kalendern öffne den aktuellen Tag und starte das Spiel; bei Ziehungen prüfe, dass der Spielbutton aktiv ist.
4. Mache nur ein einziges Wettspiel pro Site. Wenn der Button deaktiviert ist oder das Limit bereits erreicht ist, markiere `già giocato` und nicht unter keinen Umständen erzwingen.
5. Überspringe Wettbewerbe, die Follow, Like, Kommentar, DM oder Story auf Instagram oder Facebook verlangen.
6. Nicht bezahlen, nicht kaufen, keine neuen Newsletter aktivieren und keine Marketing-Einwilligungen ändern.
7. Wenn ein CAPTCHA erscheint, halte auf dieser Site an und bitte den Nutzer, es mit dem Browser-Takeover auf dem angegebenen Tab zu lösen (tab_id oder Titel): nicht versuchen, es zu umgehen, denn die Session bleibt im Browser und der Nutzer sieht dieselbe Seite. Sobald er fertig ist, nimm einen frischen Snapshot dieses Tabs, setze vom selben Punkt fort ohne alles neu zu kompilieren, prüfe das Ergebnis und registriere es.
8. Nach dem Absenden: Wenn eine Bestätigung per Email nötig ist (double opt-in), weise den Nutzer darauf hin, dass er den Link in seiner Email-Box klicken muss, und markiere die Anmeldung als unvollständig, bis sie bestätigt ist: ohne diesen Klick bleibt die Anmeldung unvollständig.
9. Wenn ein Passwort falsch ist oder ein Datum fehlt, halte auf dieser Site an und melde, was zum Fortfahren nötig ist.
10. Fülle Formulare nur mit den vom Nutzer bereitgestellten Daten aus (Kontakte aus dem Vault OpenBot). Erfinde keine und leite keine fehlenden Daten ab.
11. Prüfe vor dem Absenden den Screenshot/Snapshot des ausgefüllten Formulars. Wenn das Wettspiel von der Routine oder vom Nutzer autorisiert ist, fahre fort ohne eine weitere Bestätigung zu fragen; halte nur für Zahlung, Kauf, CAPTCHA, Email-Bestätigung, Passwort oder fehlendes Datum, das nur der Nutzer hat. Nie bezahlen und nie kaufen.
12. Sende die Screenshots der ausgefüllten Formulare und der Ergebnisse direkt in den Chat, wenn sie helfen, das Ergebnis oder eine Blockade zu klären.
13. Aktualisiere das Wettbewerb-Register (OpenBot-Tabelle oder Datei im Arbeitsordner), wenn es existiert, mit Link, Status, Ergebnis und Frist.
14. Schließe mit einer einzigen Nachricht auf Italienisch: eine Zeile pro Wettbewerb mit `vinto` / `non vinto` / `già giocato` / `saltato` / `in attesa di conferma email` / `bloccato` und dem kurzen Grund. Wenn es nichts zu spielen gibt, schreibe nichts.

## Erwartetes Ergebnis

- Nur eine finale Nachricht auf Italienisch, synthetisch, mit einer Zeile pro Wettbewerb und dem Ergebnis.
- Screenshots der Ergebnisse im Chat angehängt, wenn nützlich.
- Keine Zahlung, kein Kauf.
- Wettbewerb-Register aktualisiert, wenn es existiert.
- Keine sensiblen Daten, Passwörter oder Schlüssel im Chat.
- Die CAPTCHA mit dem Browser-Takeover gelöst und die Email-Bestätigungen bis zum Abschluss nachverfolgt.

## Prüfung

- Prüfe, dass jeder Wettbewerb eine Zeile mit Ergebnis und Grund hat.
- Vergleiche die gemeldeten Ergebnisse mit den Screenshots und mit dem Register.
- Wenn eine Site blockiert ist, muss die Zeile angeben, was zum Entsperren nötig ist.
- Nach einem gelösten CAPTCHA prüfe, ob ein frischer Snapshot gemacht und das Ergebnis registriert wurde.
- Für jeden double opt-in prüfe, dass die Anmeldung bis zur Bestätigung des Email-Klicks durch den Nutzer als unvollständig markiert ist.
