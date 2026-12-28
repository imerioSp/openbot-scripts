---
name: Profil für persönliche Formulardaten
description: Füllt Formulare mit den im OpenBot-Vault bereits gespeicherten persönlichen Daten, statt sie jedes Mal zu fragen. Nutze es für Anmeldungen, Ausschreibungen, Checkout und Formulare, die Name, Nachname, Steuercode, Telefon, Adresse oder E-Mail fragen.
---

# Profil für persönliche Formulardaten

## Ziel
Die bereits bekannten Daten des Nutzers nutzen und nur fragen, was wirklich fehlt.

## Vorgehen
1. Suche vor dem Schreiben im Chat im Vault: `openbot_browser.list_vault_items` und wähle das Item `contact`, das zur Person oder zum Konto des Formulars passt.
2. Bilde die Formularfelder auf die Vault-Daten ab: Name, Nachname, Steuercode, Telefon, E-Mail, Adresse, PLZ, Stadt, Provinz, Land.
3. Fehlt ein Feld im Vault, suche es vor der Anfrage in den bereits gespeicherten dauerhaften Memories (`openbot.search_memories`, z. B. «Geburtsdatum», «Geschlecht»): ist der Wert da, nutze ihn, ohne ihn dem Nutzer zu wiederholen.
4. Fehlt das Feld auch dort, erfinde es nicht und leite es nicht ab: nutze `openbot_browser.request_vault_item` mit `kind=contact` und den bekannten Feldern, oder stoppe dieses Formular und melde in einer Zeile das fehlende Feld.
5. Fülle das Formular mit `openbot_browser` im offenen Tab. Keine persönlichen Daten in den Chat, in geteilte Tabellen oder geteilte Dateien einfügen.
6. Nach dem Ausfüllen einen Snapshot aufnehmen und jedes Feld prüfen. Vor dem Absenden die Vorschau zeigen und Bestätigung fragen, außer wenn der Nutzer das Absenden bereits gebilligt oder die Routine es vorsieht.
7. Verweigert die Seite einen Wert, melde die exakte Meldung und probiere nicht zufällig Werte erneut.

## Einschränkungen
- Ein Vault-Wert wandert niemals ohne Notwendigkeit in eine andere App oder in ein anderes Konto.
- Keine Passwörter, OTP oder Steuercodes in der Skill, im Memory oder in einem Report speichern.
- Ist das Vault nicht verfügbar, sage es und was nötig ist; frage keine sensiblen Daten im Chat.

## Prüfung
- Jedes ausgefüllte Feld stammt aus dem Vault, aus einem bereits gespeicherten Memory oder vom Nutzer in diesem Moment.
- Kein erfundener Wert.
- Das Absenden erfolgte nur mit bereits gegebener Bestätigung oder Autorisierung.