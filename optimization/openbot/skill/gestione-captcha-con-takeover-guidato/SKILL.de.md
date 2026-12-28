---
name: CAPTCHA-Management mit geführtem Takeover
description: "Behandelt ein CAPTCHA, ohne es zu umgehen: erkennt die Blockade, fordert den menschlichen Takeover im persistenten Browser an, wartet auf das Ergebnis und setzt den Fluss fort. Nutze sie, wenn ein Formular, ein Login oder eine Wettbewerb-Seite ein CAPTCHA anzeigt, das du nicht allein bewältigen kannst."
---

# CAPTCHA-Management mit geführtem Takeover

## Ergebnis

Das CAPTCHA wird von einer Person gelöst, oder die Blockade wird klar gemeldet. Du versuchst niemals, es allein zu lösen oder zu umgehen.

## Verfahren

1. Erkenne die Blockade: Text „captcha", „Sicherheitsprüfung", „du bist kein Roboter", auszuwählendes Bild oder Widget, das nicht reagiert.
2. Halte an und lade die Seite nicht wiederholt neu. Ein blinder Retry verbraucht die Session und löst nichts.
3. Im persistenten Browser öffne mit `openbot_browser.request_takeover` mit reason `captcha` den Takeover auf der blockierten Seite.
4. Warte auf das Ergebnis des Takeovers. Wenn er zurückkommt, mache erneut einen Snapshot der Seite und prüfe, dass das CAPTCHA weg ist.
5. Setze beim nächsten Schritt des ursprünglichen Flows fort, ohne von vorn zu beginnen.
6. Wenn der Takeover nicht verfügbar ist oder zweimal ins Leere läuft, melde: Seite, URL, CAPTCHA-Typ, was du versucht hast und was nötig ist.

## In einer Routine

Rufe `request_takeover` nicht in einem Routine-Run auf. Melde die Blockade mit Seite und URL und halte dort.

## Einschränkungen

- Das CAPTCHA niemals mit automatischer Erkennung, externen Diensten oder falschen Overlays lösen.
- Nie erklären, ein Formular gesendet zu haben, wenn das CAPTCHA nicht wirklich überstanden wurde.
- Keine Zugangsdaten im Chat anfragen.

## Prüfung

Der Fluss setzt von der entsperrten Seite fort und die nächste Aktion gelingt, oder die Blockade wird mit überprüfbaren Daten gemeldet.
