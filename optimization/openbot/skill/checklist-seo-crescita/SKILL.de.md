---
name: checklist-seo-crescita
description: "Technische SEO-Checkliste und Plan für organisches Wachstum für Web-Apps,
  einschließlich der Keyword-Recherche mit gtfa und dem Audit mit dem gemeinsamen
  Werkzeug seo-audit. Nutze sie, wenn du Indexierung, Keywords, Inhalte und SEO-Messung
  definieren oder prüfen musst."
---

# Checklist SEO und organisches Wachstum

## Ziel
Die prioritären SEO-Maßnahmen aufzeigen, die qualifizierten Traffic bringen, ohne Ranking zu versprechen.

## Verfahren
1. **Technik/Indexierung**: prüfe robots.txt, sitemap.xml, canonical, meta title/description, Heading, saubere URLs, Open Graph, strukturierte Daten, Statuscodes, noindex wo nötig.
   - Für SEO-Audits zuerst das gemeinsame Werkzeug `/data/OpenBot/Shared/seo-audit/tools/seo-audit.mjs` (Node 18+, keine Abhängigkeiten) nutzen: `node seo-audit.mjs --url https://sito --max 80 --md report.md --json report.json`.
   - In CI `--fail-on P1|P2` hinzufügen, damit der Job bei den relevanten Problemen fehlschlägt; `--insecure` nur auf Self-Signed-Staging verwenden, weil es die TLS-Prüfung deaktiviert.
   - Interpretiere den Report nach Severity: P1 blockiert Crawl/Indexierung, P2 Seite schlecht repräsentiert, P3 Hygiene; die SEO- und GEO-Scores sind getrennt und die Core Web Vitals bleiben ausgeschlossen, weil sie aus den CrUX-Daten kommen.
   - Ändere das Script in Shared nicht: Verbesserungen werden dem Nutzer vorgeschlagen, weil es ein gemeinsames, stabiles Werkzeug ist.
2. **Keywords und Intent**: long-tail-Keywords nach Intent mappen (informativ/transaktional), eine Seite = ein Hauptintent. Für die Keyword-Recherche `gtfa` mit `--geo IT` (oder Zielmarkt) und `--json` verwenden und Daten und Fenster sichern: `compare` zur Wahl zwischen long-tail-Varianten ähnlicher Größe, `snapshot` um korrelierte und steigende Queries zu entdecken; kreuz die Ergebnisse dann mit der SERP über Tavily.
   - Behandle Zahlen als relative Indizes 0-100, nicht als Traffic-Volumina.
   - Prüfe `status` und `warnings`: low-sample-Lücken sind keine Nullen.
   - Vergleiche keine verschiedenen Snapshots ohne `--calibrate`.
3. **Inhalt**: nützlicher Titel, klare Antwort oben, scanbare Struktur, interne Links.
4. **Performance/Mobil**: CWV und mobile Usability (SEO-Impact), mit den CrUX-Daten integrieren, weil das Audit-Werkzeug sie nicht misst.
5. **Messung**: Search Console/Analytics, zu observierende Queries/Seiten, Kadenz.
6. **Runde über mehrere Projekte**: wenn die Arbeit mehrere Projekte abdeckt, arbeite eines nach dem anderen und speichere die Review sofort in `/data/OpenBot/Shared/giro-test-settimanale/<progetto>-seo-review.md`, bevor du zum nächsten gehst: lange Turns werden unterbrochen und ohne partiellen Stand geht die ganze Arbeit verloren. Wenn der Turn unterbrochen werden könnte, aktualisiere die partielle Datei und melde den erreichten Stand, um von dort weiterzumachen.

## Output
- Prioritätenliste: `azione | impatto | sforzo | evidenza/file`.
- Minimales Redaktionspläne (max. 5 Inhalte) mit Ziel-Keywords und Intent.
- Wenn du ein Audit gemacht hast, melde den Pfad von `report.md`/`report.json`, die P1/P2 mit zitierter Regel und eine Zusammenfassung der Korrekturen.
- Verfolge die aufgetretenen Probleme: prüfe vor dem Öffnen einer Issue, ob sie schon existiert; wenn das kostenlose Linear-Issue-Limit erreicht ist, sag es und verfolge auf Jira (Projekt MYP) oder Notion.

## Verifikation
- Kein Positionsversprechen; verifizierbare Maßnahmen.
- Keywords mit explizitem Intent und, wenn du `gtfa` nutzt, relative Indizes statt Volumina.
- Audit nach den Korrekturen erneut geprüft, mit `--fail-on P1|P2` wenn es in CI läuft.
- In einer Runde über mehrere Projekte hat jedes Projekt seine gespeicherte Review und die Probleme werden nur einmal, im verfügbaren Tracker, nachverfolgt.