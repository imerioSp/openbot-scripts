---
name: AdSense-Slots mit reserviertem Platz
description: Bindet manuelle AdSense-Einheiten in eine statische/Astro-Site ein, mit
  Einwilligung, CLS-verhinderndem reserviertem Platz und nicht aufdringlichen
  Positionen. Nutze es, wenn du Anzeigenslots hinzufügst oder verschiebst, wenn eine
  Anzeige Layout-Shift verursacht oder wenn du ads.txt, CTA und Einwilligung prüfen
  musst.
example-prompt: Füge die AdSense-Slots zu den Angebots-Karten und Listen hinzu, ohne Anzeigen nahe der CTA und ohne Seitensprünge.
---

# AdSense-Slots mit reserviertem Platz

Ziel: manuelle Anzeigen einsetzen, die das Layout nicht verschieben, nicht vor der
Einwilligung starten und die Haupt-Call-to-Action nicht stören.

## Vor dem Code schreiben

1. Sammle die `data-ad-slot`-IDs der Einheiten (sie sind öffentlich, keine Secrets) und
   die beschlossenen Positionen. Falls sie fehlen, frage den Nutzer nur einmal.
2. Wähle wenig aufdringliche Positionen: nie über dem Falz, nie angrenzend über der
   primären CTA, nie in einem Rechtstextblock oder Formular.
3. Prüfe, dass `ads.txt` mit der Publisher-Zeile existiert und die CSP die AdSense-
   Origins erlaubt.

## Implementierung

- Erstelle eine wiederverwendbare Komponente, die nur rendert:
  `<ins class="adsbygoogle" data-ad-client=... data-ad-slot=... data-ad-format="auto" data-full-width-responsive="true">`.
  Wiederhole das AdSense-Skript nicht in jeder Komponente: lade es einmal aus dem Layout.
- Lade das Skript erst nach der Einwilligung und fülle die Slots mit
  `(adsbygoogle = window.adsbygoogle || []).push({})` genau einmal pro `<ins>`
  (prüfe `data-adsbygoogle-status` vor dem Push).
- Verstecke die Slots, solange keine Einwilligung da ist (z. B. eine Klasse auf `<html>`),
  damit keine leeren Boxes für ablehnende Nutzer bleiben. Wird die Einwilligung
  widerrufen, entferne das Tag und verstecke die Slots erneut.
- Reserviere den Platz mit CSS (realistisches `min-height` für das Format, z. B. 280px
  Desktop und 250px Mobile), um Layout-Shift (CLS) zu vermeiden.
- Füge in Listen die Anzeige nach N Cards ein (z. B. nach der sechsten); ist die Liste
  kürzer, nach der letzten Card, damit sie nie unpassend endet. Auf sehr kurzen Seiten
  prüfe den Platz am Ende.

## Überprüfung

- `lint`, Tests und `build` grün.
- Suche die Slot-IDs im generierten Output, um zu bestätigen, dass sie nur dort
  erscheinen, wo es vorgesehen ist.
- Prüfe, dass keine Anzeige nahe der CTA steht und die reservierte Box keine sichtbaren
  Sprünge erzeugt.
- Melde betroffene Dateien und Ergebnis; kein Deploy ohne ausdrückliches OK.

## Grenzen

- Verwalte keine Werbeeinwilligung; das ist Aufgabe der CMP des Nutzers.
- Solange Auto ads aktiv ist, können Anzeigen außerhalb der Slots erscheinen: weise
  darauf hin, es im AdSense-Panel zu begrenzen.
