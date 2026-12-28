---
name: audit-a11y-ux-writing
description: Checklist für Barrierefreiheits-Audits (WCAG 2.2 AA) und UX Writing auf Italienisch auf Web-Seiten/UI. Verwende sie, wenn du einen Screen, einen Flow oder Interface-Texte prüfen musst.
---

# Barrierefreiheits- und UX-Writing-Audit

## Ziel
Ein kurzes, umsetzbares Report erstellen: gefundene Probleme, Nutzerimpact, konkrete Korrektur.

## Verfahren
1. **Kontext**: identifiziere Seite/Flow, Nutzerziel, Hauptgerät (Mobile/Desktop).
2. **Automatische Prüfung** (wenn du eine URL oder ein lokales Build hast): starte vom Output der Tools, nie vom Verdikt:
   - `pa11y --standard WCAG2AA --reporter json <url>`
   - `axe <url> --tags wcag2a,wcag2aa,wcag21aa,wcag22aa`
   - Lighthouse (CLI oder MCP): `lighthouse <url> --chrome-flags="--headless=new --no-sandbox" --output=json --output-path=/tmp/opencode/lh.json` oder das MCP-Tool `lighthouse`. Nützlich für Barrierefreiheit, Best Practices und SEO zusammen; lies die einzelnen Audits, nicht nur den Score.
   - `achander pair "#999" "#fff"` für einen schnellen Kontrast zwischen zwei Farben; `achander audit --file pagina.html` oder `--url https://...` für ein schnelles WCAG-2.2-Audit (ergänzt axe-core und Lighthouse, nützlich für eine Vorher/Nachher-Prüfung nach einer Korrektur).
   - Für eine Prüfung der ganzen Website: `siteone-crawler` (falls verfügbar) gibt einen Überblick; prüfe dann die gemeldeten Punkte von Hand.
   - Wenn der Browser nicht gefunden wird, zeige auf das gemeinsame Chrome: `CHROME_PATH=/data/OpenBot/Shared/ms-playwright/<chrome executable>`.
   Öffne jede Meldung, prüfe, ob sie real ist, und gib ihr Priorität; melde keinen rohen Lärm.
3. **Mobile Prüfung** (Touch-Target, Focus, Layout): nutze WebKit mit iPhone-Emulation. Führe `pw-webkit mio-script.js` aus; im Code `webkit.launch({ headless: false })` und `newContext({ ...devices['iPhone 15'] })`, wobei das Wrapper-Display mit Xvfb verwaltet wird (`headless: true` funktioniert ohne EGL-Display nicht). Betrachte es als WebKit, nicht als Safari iOS: zuverlässig für Rendering und JS, nicht für exklusive Apple-Funktionen (Pay, Passkey), deshalb keine spezifischen Safari-iOS-Verhaltensnahmen zuschreiben.
4. **Barrierefreiheit (WCAG 2.2 AA)**: prüfe Tastatur (Tab-Reihenfolge, sichtbarer Focus, keine Fallen), Screenreader (Namen/Rollen/Zustände, Landmark, Heading), Kontrast und Text (Größe, Abstand), Formulare (Label, Fehler, Hinweise), Medien/Icons (Alt/Text), Zustände (leer, Laden, Fehler, Erfolg), Skip-Links und Touch-Targets.
5. **UX Writing (Italienisch)**: klarer, konsistenter Microcopy, gleicher Begriff für dieselbe Sache, Aktionsverben, Fehler, die erklären, was passiert ist und wie man es behebt, kein unnötiger Jargon, konsistenter Ton.
6. **Priorität**: nach Impact sortieren (blockierend / hoch / mittel / niedrig).

## Ausgabe
- Problemliste: `wo | Problem | Impact | vorgeschlagener Fix | Priorität`.
- Max 10 Punkte, die schwersten zuerst. Fehlt eine Angabe, sag es.

## Verifikation
- Jedes Problem zeigt auf ein konkretes Element.
- Jeder Fix ist ohne Ambiguität anwendbar.
- Die mobilen Prüfungen deklarieren, dass sie in WebKit mit iPhone-Emulation statt auf Safari iOS durchgeführt wurden.