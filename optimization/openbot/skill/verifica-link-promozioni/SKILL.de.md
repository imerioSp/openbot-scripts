---
name: Prüfung Promo-Links
description: "Prüft Links zu Aktionen und Geschenken, indem die Seite wirklich geöffnet
  wird: bestätigt, dass das Angebot existiert, verwirft generische oder unpassende Seiten
  und markiert blockierte als unverifiziert. Nutze sie, bevor ein Kandidat gespeichert
  wird."
---

# Prüfung von Promo-Links

## Vorgehen
1. Vom Kandidaten mit URL, Marke, Titel und Typ aus der Suche starten.
2. Die URL kanoniseren (Tracking-Parameter und Fragmente entfernen) und als Deduplizierungsschlüssel nutzen.
3. Die URL mit einem echten HTTP-Request auf der Seite öffnen: vertraue nicht nur auf das Search-Snippet, denn das Snippet kann ein abgelaufenes oder abweichendes Angebot beschreiben.
4. Je einen Request pro Domain, mit 2-5 Sekunden Pause, und robots.txt respektieren.
5. Redirects folgen und finalen Status sowie finale URL notieren.
6. Status interpretieren: 200 → weiter; 404/410 → verwerfen; 429, Captcha, Block oder Timeout → nicht umgehen, `source_unverified` mit `confidence` low markieren oder verwerfen und den Block melden.
7. Finale URL prüfen: sie muss die Promo-Seite sein, nicht Homepage, Login, Accountbereich oder eine generische Kategoriesteite.
8. Seiteninhalt lesen: prüfe, dass das Angebot wirklich da ist (Produkt, Preis oder Gratis, Bedingungen, Versand, Frist, nutzbar aus Italien). Ein 200 mit « non trovato » oder unpassendem Inhalt ist ein Soft-404: verwerfen.
9. Ist die Promo vorhanden und gültig, den Datensatz Offer + CashbackDetails (`cashback_details` verschachtelt) nur mit den auf der Seite gelesenen Daten bauen.
10. Nicht prüfbares Feld → `null` + `confidence` low; erfinde niemals Daten, Preise oder Links. Zulässige `notes_flags`: `price_to_verify`, `manual_review`, `shipping_risk_low`, `source_unverified`, `trial_renewal`.
11. Vor dem Speichern in der gemeinsamen OpenBot-DB nach derselben `source_id`, der kanonischen URL oder Marke+Titel+Typ suchen; existiert etwas, überspringen oder nur mit besseren verifizierten Daten aktualisieren, damit ein zweiter Lauf keine Duplikate erzeugt.
12. In der il progetto-Kandidaten-Tabelle speichern, falls sie existiert, sonst nur `progetto_candidates` mit den Feldern des Datensatz plus `candidate_id`, `source_id`, `run_id`, `saved_at` anlegen. Keine anderen Tabellen ändern oder löschen.
13. Die vom Batch vergebenen Felder nicht setzen: `id`, `slug`, `status`, `published_at`, `archived_at`, `created_at`, `updated_at`.
14. Nicht in `data/offers.json` schreiben, nichts veröffentlichen und die Site nicht ändern.

## Ausschlüsse
- Wettbewerbe und Verlosungen, Cashback unter 100 %, Rabatte und Coupons, abgelaufene oder aus Italien nicht nutzbare Angebote sowie Duplikate verwerfen.
- Fehlen Provider, Suche, Browser oder DB oder sind sie in Fehler, keine Teilergebnisse speichern: melden und stoppen.
- Kein Kauf, keine Anmeldung, keine Zahlung, kein Formularversand; keine personenbezogenen Daten.

## Erwartetes Ergebnis
- Nur verifizierte Kandidaten in der DB gespeichert; jeder Verwurf mit URL und Grund.
- Bericht im Chat auf Italienisch, knapp, maximal 15 Zeilen: Datum, genutzter Provider, HTTP-Requests und Websuchen im Verhältnis zum Budget, gefunden/gültig/Duplikate/verworfen/Fehler, physisch/digital/Cashback 100 %, Tabelle und `run_id`, Blocks. Ist nichts gefunden, eine Zeile mit 0 Angeboten und dem Grund.

## Überprüfung
- Jeder gespeicherte Datensatz hat finale URL 200, Promo-Seite und tatsächlich vorhandenes Angebot.
- Kein Feld ohne Lesung gefüllt; nicht Prüfbare sind `null` mit confidence low.
- Ein zweiter Lauf am selben Tag erzeugt keine Duplikate.
- Der Bericht nennt das tatsächlich genutzte Budget und jeden gefundenen Block.
