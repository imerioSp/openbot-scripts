---
name: validare-pronuncia-con-suno
description: Führt einen echten A/B-Test auf Suno durch, um zu prüfen, ob eine
  gesteuerte Schreibweise die gesprochene Aussprache tatsächlich verändert, und
  aktualisiert anschließend die Inhalte, wobei Getestetes von Hypothesen getrennt wird.
  Nutze sie, wenn du Akzente, Doppelkonsonanten, Hiatus oder andere phonetische
  Korrekturen vor ihrer Veröffentlichung validieren musst oder wenn neue Testergebnisse
  eintreffen.
---

# Aussprache mit Suno validieren

## Vorgehen

1. **Frage das OK für Credits und Account.** Nutze Suno-Account und Credits nur mit ausdrücklicher Erlaubnis. Veröffentliche nichts und gib ohne OK nichts aus.
2. **Wähle genau eine Teststrophe**, identisch für A und B, die die Zielwörter enthält. Ändere jeweils nur eine Variable, sonst ist der Unterschied nicht zuordenbar.
3. **Definiere A und B:** A ist die normale Schreibweise, B die zu prüfende gesteuerte Schreibweise (Akzent, Bindestrich, Silbenteilung). Notiere die Varianten exakt.
4. **Rechne die Credits vor der Generierung.** Eine Generierung kostet N Credits und jeder Take kommt hinzu: berechne, wie viele A/B-Paare du wirklich schaffen kannst. Mit wenigen Credits bleibt der Test ein Hinweis, kein Beweis.
5. **Generiere mit dem Suno-MCP-Connector** (Audio-Erzeugung, Warten, Analyse, Stimmen). Halte Stil, Stimme und Parameter für A und B identisch.
6. **Vergleiche innerhalb desselben Stücks, mit 2 Takes pro Variante.** Vergleiche keine verschiedenen Stücke. Frag dich nur: Hat sich das Zielwort verändert? Wenn ja, ist der Fall mit Ergebnis getestet; wenn nein, muss die Korrektur herabgestuft werden.
7. **Erfasse den Zustand jedes Falls:** getestet-besteätigt, `[testato: nessun effetto]`, unvollständig, nicht getestet. Zähle keinen widerlegten Fall oder einen ohne A/B-Ergebnis zu den aktiven Korrekturen. Ein Copyright-Filter oder ein Fehler sind kein Ergebnis: sie sind ein unvollständiger Test.
8. **Aktualisiere die angegebenen Dateien** (Kundenversionen IT und EN, oder nur die geforderten): entferne widerlegte Korrekturen, markiere `[ipotesi]` und `[non testato]`, aktualisiere Zählung, Ergebnisteil, Checkliste und Restcredits.
9. **Fasse das interne Master nicht an**, wenn es nur um die Kundenversionen geht, und **veröffentliche nichts** ohne OK.
10. **Antworte mit dem, was du geändert hast**, und der neuen Zählung der aktiven Korrekturen.

### Regeln gegen die typischen Fehler

- Akzent (z. B. Wort mit Betonung auf der Vor- oder Endsilbe): kann die Ausgabe unverändert lassen, weil das Modell das Zeichen oft ignoriert. Präsentiere es nicht als Lösung ohne A/B.
- Bindestrich: erzeugt keine Pause bei Doppelkonsonanten oder im Hiatus. Biete ihn nicht als automatischen Fix an.
- Doppelkonsonanten: kommen oft schon verdoppelt mit normaler Schreibweise heraus. Prüfe den Basisfall, bevor erfindest du eine gesteuerte Schreibweise.
- Hiatus: zwei benachbarte Vokale können bereits getrennt werden. Teste eine Generierung mit mehreren Takes, nicht einen einzelnen Höreindruck.
- GL, GN, SC und Betonung: im erweiterten Test hat die gesteuerte Schreibweise (fami-lia, fami-lya, si-nyo-ra, shenza, amooore) die Aussprache nicht zuverlässig verändert. Füge sie ohne neuen A/B nicht den aktiven Korrekturen hinzu.
- Copyright-Filter: kann eine Variante blockieren. Melde den Fall als unvollständig und leite daraus nichts über die Aussprache ab.

## Wie der Nutzer das Ergebnis will

- Klares Italienisch, direkter Ton mit « du »; in den Kundenversionen keine internen Namen, Accounts oder Arbeitsabschnitte.
- Jede Korrektur hat einen ausdrücklichen Zustand: getestet (mit Ergebnis), Hypothese oder nicht getestet/unvollständig.
- Keine erfundenen Zahlen: gib stets die Restcredits an und was fehlt.
- Konsistente Zählungen zwischen Titel, Untertitel, Ergebnisteil und Checkliste (Gesamtfälle getrennt von aktiven Korrekturen).
- Aktualisierst du Italienisch und Englisch, halte sie synchron und mit dem richtigen Sprachmarker.
- Bei wenigen Credits schreibe klar « Hinweis, kein Beweis ».

## Wie prüfen

- Jeder A/B-Fall nennt: Variante A, Variante B, Anzahl der Takes, Ergebnis.
- Widerlegte Fälle sind als `[testato: nessun effetto]` markiert und keine widerlegte Korrektur ist noch als aktiv gelistet.
- Aktive Korrekturen = Gesamtfälle − widerlegte Fälle − nicht getestete oder unvollständige Fälle.
- Die Restcredits sind notiert und konsistent damit, ob weitere Tests möglich sind.
- Die Kundenversionen enthalten keine internen Namen; Absätze in anderer Sprache haben den richtigen `lang`-Marker.
- Der interne Master ist unverändert, wenn nicht gefordert, und nichts wurde ohne OK veröffentlicht.
