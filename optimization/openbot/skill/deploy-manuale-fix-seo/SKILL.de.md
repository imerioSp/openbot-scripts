---
name: Manuelles SEO-Fix-Deployment
description: "Koordiniert das manuelle Deployment eines SEO-Fixes in Produktion, wenn die
  CI blockiert ist: lässt den Fix von FrontendBot vorbereiten und verifizieren, lässt
  DevOpsBot eine noindex-Preview veröffentlichen, prüft 301, Sitemap und Feed, und
  fordert erst mit den OK der Revisoren das Go-live und die Riverifikation mit
  seo-audit. Nutze es, wenn ein SEO-Fix ohne funktionierende CI-Pipeline online gehen soll."
---

## Vorgehen

1. **Rahmen: Fix und Block.**
- Starte mit dem Audit-Report: identifiziere die Anomalie, ihr P-Level und die betroffenen URLs.
- Bestätige, dass die CI blockiert ist und der Nutzer das manuelle Deployment ausdrücklich verlangt hat; ohne ausdrückliche Anforderung kein Deployment auslösen.
- Ist der Fix unklar oder fehlt ein Branch/Patch, halt an und frage.

2. **Schreibe das Briefing für FrontendBot.**
- Gib Diagnose, erwartetes Verhalten und Akzeptanzkriterien an: eine einzige kanonische Seite für das Duplikat, 301 von der verlierenden URL zur behaltenen (mit und ohne abschließendem Slash), Ausschluss der Near-Duplikate, Tests.
- Frag als Antwort Branch, Commit, anwendbaren Patch und Verifikationsevidenzen an.
- Schreibe keinen Code: den Fix produziert FrontendBot.

3. **Verifiziere die Lieferung von FrontendBot.**
- Führe `npm run build`, `npx vitest run`, `npx astro check` aus.
- Prüfe, dass die verlierende URL nicht in Sitemap und Feed vorkommt und dass es nur eine Seite für das Paar gibt.
- Fehlen Build, Tests oder Check, gib den Fehler an FrontendBot zurück und fahre nicht fort: das manuelle Deployment überspringt die automatischen CI-Checks.

4. **Übergib an DevOpsBot.**
- Gib Branch/Commit/Patch und die Evidenzen weiter und frage ausdrücklich: zuerst eine Preview mit noindex, Produktion erst nach den expliziten OK von Test Engineer und CodeReviewBot, keine Änderung an der Produktion vorher.
- Lass es bestätigen, dass noch nicht deployed wurde: der Code muss vor dem Deployment existieren.

5. **Validiere die noindex-Preview.**
- Prüfe das noindex (Header oder Meta), dass die alte URL mit 301 antwortet und dass das Ziel den abschließenden Slash hat: ein 301 zur URL ohne Slash erzeugt einen zweiten 308.
- Prüfe einen einzigen Eintrag in Sitemap und Feed und dass die anderen Seiten unverändert sind.
- Nützliche Befehle: `curl -sI <url>`, `curl -s <url>/sitemap.xml`, `curl -s <url>/feed.xml`.
- Sind das 301 oder die Duplikate nicht korrekt, melde an FrontendBot/DevOpsBot und frage nicht das Go-live an.

6. **Sammle die expliziten OK.**
- Nötig sind die OK von Test Engineer und CodeReviewBot, zusätzlich das vom Nutzer; ohne alle das Produktions-Deployment nicht anfragen.
- Fragt ein Revisor Änderungen, gehe zurück zu Punkt 3.

7. **Nach dem Deployment: riverifiziere das Live.**
- Prüfe den 200 auf den Hauptseiten und den Feed, das 301 von der alten URL, einen einzigen Eintrag in Sitemap/Feed, vorhandene Security-Header, kein noindex.
- Starte `seo-audit` erneut auf dem Live und vergleiche die P1/P2/P3-Zählungen mit dem ursprünglichen Audit.
- Nutze `check-headers --production` für die Header, falls verfügbar.

8. **Schließe den Kreis.**
- Melde Ergebnis, SHA, Preview- und Live-URL, durchgeführte Verifikationen.
- Weise darauf hin, dass das manuelle Deployment die Pull Request nicht schließt: der Branch ist in Produktion, main aber nicht, also muss gemerged werden, wenn die CI wieder grün ist.

## Erwartetes Ergebnis
- Eine kurze Zusammenfassung auf Italienisch für den Nutzer: was korrigiert wurde, Status des Deployments, Live-Verifikationen mit den P1/P2/P3-Zählungen, was offen bleibt und der nächste Schritt.
- Kein Deployment und keine Änderung in Produktion ohne ausdrückliche Anforderung und ohne die OK der Revisoren.

## Wie man es verifiziert
- **Preview:** noindex aktiv, alte URL mit 301 zur behaltenen Seite mit abschließendem Slash, ein einziger Eintrag in Sitemap und Feed.
- **Live:** Seiten und Feed mit 200, korrektes 301, kein noindex, Header vorhanden, `seo-audit` ohne Regressionen und P1 bei 0 oder begründet.
- **Report:** jede deklarierte Aktion hat eine Evidenz (Befehl, URL, Zählung).
