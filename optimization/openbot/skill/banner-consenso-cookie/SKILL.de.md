---
name: Cookie-Einwilligungsbanner
description: Fügt ein wiederverwendbares, konformes Cookie-Einwilligungsbanner hinzu oder überarbeitet es, mit einfacher Ablehnung, granulareren Kategorien und Skript-Blocking vor der Einwilligung. Verwende es, wenn ein Web-Projekt Cookies und Tracking verwalten muss.
---

# Cookie-Einwilligungsbanner

## Ziel
Ein einfach zu bedienendes Cookie-Einwilligung, identisch in allen Projekten, das vor der Wahl kein Tracking lädt.

## Minimale Anforderungen
- Akzeptieren und Ablehnen auf derselben visuellen Ebene. Keine Banner, die die Ablehnung verstecken.
- Getrennte Kategorien: notwendig, analytisch, Marketing, Präferenzen. Die notwendigen bleiben immer aktiv und erklärt.
- Keine nicht notwendigen Cookies vor der Einwilligung. Blockiere die Skripte, nicht nur das Banner.
- Links zu Privacy Policy und Cookie Policy und eine Möglichkeit, die Präferenzen zu öffnen.
- Einwilligung mit Datum und Version gespeichert, nach ~6 Monaten oder bei Textänderung erneuert.
- Google Consent Mode v2, wenn Google-Produkte im Spiel sind: `ad_storage`, `ad_user_data`, `ad_personalization`, `analytics_storage` standardmäßig `denied`, dann aktualisiert.
- Kurzer Text, in klarem Italienisch, mit dem Namen des Verantwortlichen und warum Cookies verwendet werden.

## Verfahren
1. Inventar: zähle bereits im Projekt vorhandene Skripte, Cookies und Drittanbieter-Domains.
2. Wiederverwendbare interne Komponente (kein externes CMP, außer auf Wunsch): Einwilligungsstatus, Kategorien, Buttons, Präferenz-Panel, Funktion zum Wiederöffnen.
3. Lade jedes Skript nur, wenn seine Kategorie erlaubt ist. Ein einziger Helper `loadIfConsented(category, loader)` vermeidet verstreute Checks.
4. Speichere die Einwilligung in `localStorage` mit stabilem Schlüssel, z. B. `cookie-consent-v1`.
5. Wende an und verifiziere auf Mobile, Tastatur, Screenreader und mit langsamem JavaScript.

## Verifikation
- Vor der Einwilligung: keine analytischen oder Marketing-Cookies und keine Anfragen an die zugehörigen Domains.
- Ablehnung: Analytics und Marketing bleiben auch nach einem Reload aus.
- Nur Analytisch akzeptieren: Marketing bleibt aus.
- Präferenzen wieder geöffnet und geändert: das Laden ändert sich ohne Reset.
- Das Banner ist per Tastatur erreichbar und nutzbar und bei 390 px Breite bedienbar.