---
name: Vorschläge für Kanal-Blocktexte
description: Präsentiere Anweisungen oder Änderungen für Kanäle als Textblöcke, bereit zum Kopieren und Einfügen in den Chat, pro Kanal, ohne Zwischenschritte oder Bestätigungsanfragen. Zum Einsatz, wenn du Titel, Anweisungen oder Kanälmitglieder an den Nutzer vorschlägst.
---

## Verfahren

1. **Vorbereite alle Vorschläge in einem Zug.** Bevor du antwortest, vervollständige die gesamte Bearbeitung (Text, Titel, Mitglieder): die Vorschläge müssen endgültig sein, keine Entwürfe.
2. **Format: ein Textblock pro Kanal.** Für jeden Kanal einen Textblock, eingefasst durch Abschnitte `##` mit dem Kanalnamen (und kurzer ID falls bekannt), bereit zum Kopieren und Einfügen in den Chat. Eine Nachricht mit allen Kanälen.
3. **Interne Struktur jeder Anweisung** (vollständige Ersatzung): `Zweck:`, dann Sektionen `Status`/`Pipeline` (falls nötig), `Rollen` (eins pro Zeile, «Name: Aufgabe»), `Bindungen` (0€ Kosten ohne expliziten OK, Deploy/Merge nur mit OK und CI grün, Geheimnisse), `Output` (Ergebnis, Zustand, nächste Aktion).
4. **Titel:** wenn sich der Titel ändert, schlage ihn im Block oder neben der Kanal-Sektion vor, als fertiger Text, nicht als Erklärung.
5. **Keine Zwischenschritte:** frage nicht «procedo?» oder präsentiere Optionen A/B/C für das Format; das Liefern der Blöcke ist bereits die Aktion.
6. **Keine Bestätigung noch Dankeschön:** nachdem der Nutzer eingefügt hat, wende die Änderungen an und liefere nur das Ergebnis (was angewendet wurde, überprüft).
7. **Vermeide Meta-Referenzen:** innerhalb der Blocks nichts darüber, wie die Anweisungen verfasst wurden, oder Referenzen zu vorherigen Gesprächen; die Blocks müssen autonom und lesbar sein für jeden, der sie in den Chat kopiert.

## Fallstricke

- Gruppiere niemals mehr als einen Kanal in einem einzigen Block: wenn sie verbunden sind, das Einfügen landet im falschen Kanal.
- Markiere die Blocks nicht als «Vorschlag» oder «zur Bestätigung»: der Nutzer kopiert direkt; ein unklarer Text erstellt einen zusätzlichen Durchlauf.
- Veröffentlichte die Blocks nicht, wenn auch nur ein gewünschter Kanal fehlt: der Durchlauf muss alle Änderungen in einem Durchlauf abdecken, sonst brauchen Ergänzungsdurchläufe.
- Wenn eine Plattform-Grenze die Anwendung blockiert (ex. Warteschlange oder Nachrichtenlimit), signalisiere es in einer Linie nach den Blöcken, ohne die Lieferung zu unterbrechen.

## Erwartetes Ergebnis

Ein einziger Text mit: Sektion `##` für jeden Kanal, ein Textblock `text` kopierbar für jeden, alle Änderungen (Anweisungen, Titel, Mitglieder) abgedeckt. Endgültige Überprüfung: jeder Block ist autonom, vollständiger Ersatz, ohne Geheimnisse oder persönliche Daten, und die Anzahl der Kanäle stimmt mit der Anfrage überein.