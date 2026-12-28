---
name: An- und Abmeldungen für Wettbewerbe
description: Meldet den Nutzer zu Online-Wettbewerben an und vollendet die
  Email-Bestätigungen per Email (Double Opt-in), und aktualisiert das Wettbewerbsregister.
  Nutze sie, wenn man sich zu einem Wettbewerb anmelden, eine Anmeldung per Email
  bestätigen oder den Status eines Kontos prüfen muss, ohne für diese Aktionen auf
  ein ok zu warten.
---

## Vorgehen

1. **Bereite die Zugangsdaten vor.** Rufe das Konto aus der OpenBot-Vault mit `openbot_browser.list_logins` ab und gib das Passwort mit `submit_secret` ein: schreibe es niemals in den Chat, denn der Chat ist kein sicherer Kanal.
2. **Lies die Teilnahmebedingungen vor der Anmeldung.** Verbieten sie die automatisierte Teilnahme, stoppe und melde es: ein Verstoß invalidiert die Teilnahme.
3. **Fülle das Formular** im persistenten Browser nur mit den vom Nutzer bereitgestellten Daten aus (Kontaktdaten aus der Vault). Fehlt ein Datum oder Wert, stoppe und frage: ein erfundenes Feld kann die Anmeldung invalidieren.
4. **Stoppe vor einem CAPTCHA** oder einer Interaktion, die der Browser nicht abschließen kann: bitte den Nutzer, einzugreifen.
5. **Sende die Anmeldung ohne auf das ok zu warten.** Der Nutzer hat An- und Abmeldungen sowie Email-Bestätigungen autorisiert: warte für diese Aktionen nicht auf eine Bestätigung.
6. **Vollende das Double Opt-in.** Öffne den per Email erhaltenen Bestätigungslink. Wurde der Link bereits benutzt, melde dich mit den Zugangsdaten aus der Vault an und prüfe, dass das Konto aktiv ist, statt den Link wiederzuverwenden.
7. **Email bereits registriert?** Erzinge keine zweite Anmeldung, wenn die Bedingungen nur eine Teilnahme zulassen: melde dich an und prüfe das bestehende Konto, wobei die Anmeldung als erledigt gilt.
8. **Aktualisiere das Wettbewerbsregister** (OpenBot-Tabelle oder Arbeitsdatei) für jeden berührten Wettbewerb: Link, Status, Ergebnis, Frist.
9. **Schließe mit einer einzigen Nachricht** an den Nutzer, auf Italienisch, eine Zeile pro Wettbewerb.

## Wann stoppen

Brich ab und melde, was nötig ist, wenn erscheint:
- eine Zahlungs- oder Kaufanfrage;
- ein CAPTCHA;
- ein falsches Passwort;
- ein fehlender Wert.

## Gewünschte Form des Ergebnisses

Kurze Zeilen auf Italienisch: Name des Wettbewerbs, Ergebnis (angemeldet / bestätigt / bereits angemeldet / übersprungen) und kurzer Grund. Das aktualisierte Register, konsistent mit dem Erledigten.

## Wie man prüft

- Das Konto ist aktiv oder die Anmeldung bestätigt.
- Das Register hat eine Zeile pro Wettbewerb mit Status und Frist.
- Kein Passwort oder keine sensiblen Daten erscheinen im Chat.
- Keine Zahlung oder kein Kauf wurde getätigt.