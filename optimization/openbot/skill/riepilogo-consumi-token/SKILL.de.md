---
name: riepilogo-consumi-token
description: Erstellt das tägliche Résumé der Token-Verbräuche und der geschätzten Kosten pro Bot und Modell, mit Vergleich zum Vortag, und veröffentlicht es im Chat und auf Telegram. Nutze es, wenn das tägliche Verbrauchs-Resümee (00:00-24:00 Europe/Rome) angefragt wird.
---

# Resümee der Token-Verbräuche

## Vorgehen
1. **Frag die Daten bei OptimizerBot mit einer einzigen Nachricht an.** Frag die Verbräuche des Tages 00:00-24:00 Europe/Rome mit dem Message-Tool und `expectsReply: true`, und frage in einem Rutsch : Tokens pro Bot und Modell, geschätzte Kosten des Tages, Gestern-Total für den Vergleich. Eine einzige Nachricht, denn jede Kette zwischen Bots verbraucht Tokens und macht das Resümee weniger lesbar.
2. **Warte auf die Antwort.** Sende keine Erinnerungsnachrichten und keine Bestätigungs- oder Dankesnachrichten : die Daten kommen als Antwort des Bots zurück.
3. **Entscheide, ob Daten da sind.** Ist die Antwort leer oder enthält keine Verbräuche, veröffentliche im Chat eine einzige Zeile, die es sagt, und halt hier, ohne etwas auf Telegram zu senden.
4. **Veröffentliche das Resümee im Chat, auf Italienisch.** Enthalten : Tokens pro Bot und Modell, Token-Gesamt (Input/Output), geschätzte Kosten in USD und EUR, Vergleich zum Vortag (prozentuale Änderung). Die Bots als Tabelle, die Totale als hervorgehobene Zeilen.
5. **Stelle die Kosten explizit.** Zeige, welche Bots/Modelle bezahlt sind und mit welchen Kosten ; präzisiere, dass kostenlose Modelle $0 wert sind, sonst wirkt das Total nicht stimmig.
6. **Sende denselben Text auf Telegram.** Nutze das Composio-Tool `TELEGRAM_SEND_MESSAGE` (nicht den Browser) mit dem in Memory gespeicherten chat_id mit einer dem Empfänger gewidmeten Marke. Gibt es diese Memory nicht, überspringe den Schritt ohne Fehler und lasse nur die Chat-Nachricht.
7. **Melde die Anomalien.** Ist eine geplante Routine nicht zur vorgesehenen Zeit gestartet, sage es im Resümee und schlage vor, zu prüfen, dass OpenBot im Abendfenster weiterläuft, oder die Zeit zu verschieben.

## Wie das Ergebnis aussehen muss
- Titel mit dem Datum des Resümees.
- Tabelle `Bot | Modello | Token`, sortiert nach absteigenden Tokens.
- Total-Zeile mit Tokens, USD- und EUR-Kosten.
- Vergleichs-Zeile zum Vortag : Tokens und prozentuale Änderung.
- Kurze Notiz, wo die Kosten liegen und ob es Anomalien gibt.

## Verifikation
- Die Summe der Tokens pro Bot deckt sich mit dem deklarierten Total.
- Der EUR-Kosten nutzt den Tageskurs und bleibt konsistent mit dem USD-Kosten.
- Die prozentuale Änderung entspricht den Totale von heute und gestern.
- Wurde Telegram nicht gesendet (Memory fehlt oder Fehler), erkläre es explizit im Chat.
