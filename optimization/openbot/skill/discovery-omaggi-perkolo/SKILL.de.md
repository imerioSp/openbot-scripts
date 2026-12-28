---
name: Discovery von Gratisgeschenken für Perkolo
description: "Führt die tägliche Discovery von Gratisgeschenken, Promotionen und 100 %-Cashback durch, die von Italien aus vollständig nutzbar sind, für Perkolo: offizielle Quellen, Link-Prüfung, Deduplizierung und Speicherung der einzigen verifizierten Kandidaten in der Tabelle perkolo_candidates. Nutze sie für die tägliche Routine zur Suche nach Gratisgeschenken oder wenn eine Anfrage einkommt, neue zu finden."
---

# Discovery von Gratisgeschenken für Perkolo

## Erwartetes Ergebnis
Nur verifizierte Kandidaten, gespeichert in `perkolo_candidates` (OpenBot-Shared-DB), ein knapper Report auf Italienisch von maximal 15 Zeilen, keine Veröffentlichung.

## Vorgehen
1. Lies den Kontrakt des Records: `/data/OpenBot/Shared/omaggi-promo-suite/prompt-ricerca-omaggi-v1.md` (Offer + CashbackDetails mit verschachteltem `cashback_details`).
2. Zähle die Anfragen: typisches Budget 15 Web-Suchen und 60 HTTP-Anfragen, maximal 15 Kandidaten und 6 pro Run gespeichert. Eine Anfrage pro Domain nacheinander, Pause 2-5 s, respektiere robots.txt.
3. Suche in den letzten 24 h: Promo, Geschenke, Gratisgeschenke und 100 %-Cashback («Provami Gratis») zu 0 € Kosten oder nur mit Versandkosten, in allen Sektoren (Beauty-Gesundheit, Food-Getränke, Haus-Tiere, Foto-Druck-Gadgets, Tech-Software-Lizenzen, Gaming, Bücher-Ebook-Streaming).
4. Starte bei offiziellen Quellen der Marke oder des Händlers. Software-Quellen, die usual funktionieren: Giveaway of the Day, SharewareOnSale, Vovsoft, Ashampoo, WonderFox, Leawo, AOMEI, iBoysoft, MobiKin, AnyViewer.
5. Öffne jeden Link mit einer echten Anfrage (`curl -L` oder `trafilatura -u <url>`), vertraue nicht dem Snippet: folge den Redirects und notiere Status und finale URL.
6. Status: 200 → prüfe den Inhalt; 404/410 → verwerfen; 429, Captcha, 403, Blockade oder Timeout → nicht umgehen, markiere `source_unverified` mit confidence low oder verwerfe und melde es.
7. Relevante finale URL: sie muss die Promo-Seite sein, nicht die Homepage, der Login, der Account-Bereich oder eine Kategorie. Ein 200 mit «nicht gefunden», «expired» oder nicht pertinentem Inhalt ist ein Soft-404: verwerfen.
8. Verifiziere das Angebot wirklich: Produkt, Preis oder Gratuität, Bedingungen, Versand, Ablauf, Nutzbarkeit aus Italien. Nicht verifizierbares Feld → `null` + confidence low; erfinde niemals Daten, Preise oder Links.
9. Dedupliziere vor dem Speichern: `source_id`, kanonische URL (ohne Tracking-Parameter und Fragment) und Marke+Titel+Typ, sowohl innerhalb des Runs als auch gegen die DB. Ein zweiter Run am selben Tag muss null Duplikate erzeugen.
10. Speichere in der Perkolo-Kandidatentabelle, falls sie existiert, sonst in `perkolo_candidates`, mit den Feldern des Records plus `candidate_id`, `source_id`, `run_id`, `saved_at`. Ändere keine anderen Tabellen. Setze nicht die Batch-Felder: `id`, `slug`, `status`, `published_at`, `archived_at`, `created_at`, `updated_at`.
11. Schreibe nicht in `data/offers.json`, veröffentliche nicht, ändere die Website nicht. Hat sich der aktive Katalog geändert, frage das Deployment bei DevOpsBot an und schließe.
12. Speichere eine Hilfsdatei `candidates-YYYY-MM-DD.json` im Workspace und den Report im Chat.

## Ausschlüsse
- Wettbewerbe und Lose, Cashback unter 100 %, Rabatte und Coupons, abgelaufene oder aus Italien nicht nutzbare Angebote, Duplikate.
- Kein Kauf, keine Anmeldung, keine Zahlung, kein Versand von Formularen; keine persönlichen Daten.
- Fehlen Provider, Suche, Browser oder DB oder sind sie im Fehler, speichere keine Teilergebnisse: melde und halt an.

## Bekannte Blockaden (zu reverifizieren, können sich ändern)
- `omaggiomania.com` und `gratisemeglio.it`: oft nicht erreichbar (Timeout).
- `scontify`: 520. `Opinagora`, `YSL`, `Epic Games`, `games.gg`: 403.
- Manche Aggregatoren linken die Homepage statt der Promo: in dem Fall verwerfen oder `source_unverified` markieren.

## Report (maximal 15 Zeilen)
Datum, verwendeter Provider, HTTP-Anfragen und Web-Suchen im Verhältnis zum Budget, gefunden/gültig/Duplikate/verworfen/Fehler, physisch/digital/100 %-Cashback, Tabelle und `run_id`, gespeicherte Angebote je eine Zeile, wichtige Verwerfungen mit URL und Grund, Blockaden. Wenn du nichts findest: eine Zeile mit 0 Angeboten und dem Grund.

## Verifikation
- Jeder gespeicherte Record hat finale URL 200, die Promo-Seite und das Angebot vorhanden.
- Kein Feld ausgefüllt, ohne es gelesen zu haben.
- Ein zweiter Run am selben Tag erzeugt keine Duplikate.
- Der Report nennt das tatsächliche Budget und jede begegnete Blockade.
