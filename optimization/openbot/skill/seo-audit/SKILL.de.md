---
name: seo-audit
description: "Automatisierter SEO-Audit einer Website: HTTP, robots, sitemap, Meta-Tags, canonical, hreflang, JSON-LD, Performance und Status in der Google Search Console und bei Bing. Nutze ihn, wenn du die Indexierung einer Website prüfen oder verbessern willst."
---

# Automatisierter SEO-Audit

## Ziel
Ein priorisierter Bericht: was die Indexierung oder das organische Wachstum blockiert, mit konkretem Fix und geschätzter Auswirkung. Keine rohe Checkliste: jeder Punkt wird ausgeführt und geprüft.

## Vorgehen
1. **Umfang**: Basis-URL, Sprachen, Ziel (Suchmaschine, Land, Haupt-Keywords). Wenn etwas fehlt, einmal nachfragen.
2. **HTTP**: Statuscodes (200 auf den Hauptseiten, echte 404 für fehlende Seiten, kein Soft-404), ein einziger Redirect auf https und die kanonische Domain, gzip/brotli-Kompression.
3. **Indexierung**: `robots.txt` (Bots erlaubt, Zeile `Sitemap:`), gültige und vollständige `sitemap.xml` (lastmod, konsistente hreflang), selbstreferenzierender canonical für jede URL, reziprokes und ausgewogenes hreflang mit `x-default`, Meta-Robots, in der Google Search Console und bei Bing eingereichte Sitemap.
4. **Meta und Inhalt**: title und description unterschiedlich und in der richtigen Länge (≈55/155 Zeichen), nur ein H1, Bilder mit alt-Attribut, Text auch ohne JS vorhanden.
5. **Strukturierte Daten**: parsebares JSON-LD (`json.loads`) und relevant (WebSite, Organization/Person, Seiteninhalt); `inLanguage` und Kontakte ergänzen, falls vorhanden fehlen.
6. **Social**: Open Graph und Twitter Card mit kanonischer URL und Bild.
7. **Performance**: `lighthouse <url> --chrome-flags="--headless" --output json --output-path=/tmp/opencode/lh.json` (oder `geo audit --url <url>`); lies die einzelnen Audits, nicht nur die Punktzahl.
8. **Search Console und Bing**: mit den Konnektoren `GOOGLE_SEARCH_CONSOLE_*` und `BING_WEBMASTER_TOOLS_*` Eigentum, registrierte Sitemap und Status der Haupt-URLs prüfen (z. B. „Crawled – currently not indexed"). Fehlende Sitemaps und URLs einreichen; Indexierung nie ohne Konnektor-Ergebnis behaupten.
9. **Keywords und Inhalte**: für die Strategie `gtfa` nutzen (`--geo IT --json`, Batch für mehrere Begriffe); den Redaktionsplan auf realer Nachfrage aufbauen.
10. **Mehrsprachig**: pro Sprache title/description/H1 in der richtigen Sprache, korrektes `html lang`, canonical und hreflang konsistent mit der tatsächlich ausgelieferten URL.

## Ausgabe
- Tabelle: `Bereich | Prüfung | Ergebnis | Auswirkung | Fix | Priorität` (Priorität: blockierend/hoch/mittel/niedrig).
- Maximal 10 Zeilen, die schwerwiegendsten zuerst. Wenn eine Prüfung nicht ausführbar ist, sage das, statt zu erfinden.

## Prüfung
- Jede Zeile hat ein mit einem Befehl oder Werkzeug gemessenes Ergebnis, kein Schlussfolgern.
- Keine Behauptung über Indexierung, Ranking oder Traffic ohne Bestätigung aus der Search Console, Bing oder gtfa.
- Die vorgeschlagenen Fixes sind für FrontendBot/BackendBot eindeutig umsetzbar.
