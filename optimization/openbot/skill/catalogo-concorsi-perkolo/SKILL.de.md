---
name: Perkolo-Wettbewerb-Katalog
description: "Vorbereiten und Aktualisieren des öffentlichen Katalogs der kostenlosen Wettbewerbe im Perkolo-Bereich Wettbewerbe: Spuren suchen, offizielle Seite und AGB prüfen, Quality Gate anwenden, Tabelle schreiben und contests.json exportieren. Nutze sie für die tägliche Perkolo-Katalog-Routine."
---

# Perkolo-Wettbewerb-Katalog

## Kontext
Eigenständige Routine, getrennt von der persönlichen: melde dich nicht an, fülle keine Formulare aus, treffe keine Wetten und fasse die persönliche Tabelle `concorsi` nicht an. Arbeite nur am öffentlichen Perkolo-Katalog. Bevorzuge MCP-Konnektoren gegenüber dem Browser, wenn sie dasselbe leisten.

## Verfahren

### 1. Run vorbereiten
- Lies den bestehenden Katalog aus der OpenBot-Tabelle `perkolo_concorsi` mit `openbot.query_data`.
- Halte das konfigurierte Tagesbudget ein (Websuchen, HTTP-Anfragen, Kandidaten, Veröffentlichungen).
- Beachte die festen Limits: max. 100 aktive Wettbewerbe insgesamt und höchstens 2 Wettbewerbe pro Veranstalter pro Run.
- Bereite die Deduplizierung über `url_ufficiale` oder `slug` vor.
- Nutze keine bereits vorhandenen Wettbewerbe erneut als neue Kandidaten.

### 2. Kandidaten suchen
- Nutze Websuche und Fetch der Seiten auf Italienisch, mit Suchanfragen wie «concorso gratuito senza acquisto», «regolamento concorso», «calendario avvento concorso», «giveaway ufficiale», «concorso letterario gratuito», «contest fotografico gratuito», «concorso Instagram regolamento» und Varianten für bekannte Marken.
- Behandle Aggregatoren und Listen nur als Spur: die offizielle Quelle ist immer die Seite des Veranstalters.
- Nimm kostenlose Gewinnspiele von Marken oder Institutionen ohne Pflichtkauf sowie kostenlose kreative Contests auf.
- Nimm Wettbewerbe mit Social-Aktivität auf, aber registriere die geforderte Aktivität bei den Voraussetzungen und verwende die Kategorie `social`, wenn der Kanal ein Social-Kanal ist.
- Schließe Wettbewerbe mit Pflichtkauf, Zahlung, Abonnement, Lotterien oder Gambling-Mechaniken aus.
- Weise eine Kategorie zu: `viaggi`, `buoni`, `prodotti`, `esperienze`, `creativi`, `social`, `altro`.

### 3. Quelle prüfen
- Öffne für jeden Kandidaten die offizielle Seite und die offiziellen AGB.
- Beide müssen mit 200 antworten. Prüfe den Status mit einer expliziten Anfrage, zum Beispiel `curl -sS -o /dev/null -w '%{http_code}' <url>`.
- Wenn der Web-Fetch der AGB scheitert, weil es ein PDF ist (`Unsupported fetched file content type: application/pdf`), verwerfe den Wettbewerb nicht: lade das PDF herunter und extrahiere den Text lokal mit `pdftotext`, zum Beispiel `pdftotext regolamento.pdf -` oder `pdftotext regolamento.pdf regolamento.txt`.
- Melde im Katalog, welche Quelle tatsächlich gelesen wurde.
- Bleibt nach diesen Versuchen eine offizielle Quelle unerreichbar, lehne sie je nach Fall als `no_regulation` oder `bad_link` ab.

### 4. Daten aus den AGB extrahieren
Lies und melde nur, was geschrieben steht: Promotor, Preis und Wert, Start- und Enddaten, Voraussetzungen (Kauf, Alter, Konto, Social-Aktivität), räumlicher Geltungsbereich und Verbot automatisierter Teilnahme.
- Wenn die AGB automatisierte Mittel verbieten, melde dich nicht an und kennzeichne den Wettbewerb als rein informativ.
- Wenn ein Feld nicht in den AGB steht, lasse es null und schreibe es in die Notizen.
- Erfinde niemals Daten.

### 5. Quality Gate anwenden
Verwerfe den Wettbewerb mit dem passenden Grund ab:
- `paid_entry`: nicht kostenlos oder Pflichtkauf.
- `no_regulation`: offizielle AGB nicht erreichbar.
- `missing_promoter`: Veranstalter nicht identifizierbar.
- `out_of_italy`: nicht von Italien aus teilnehmbar.
- `expired`: abgelaufen.
- `duplicate`: bereits im Katalog.
- `bad_link`: offizielle Seite nicht erreichbar (nicht 200).

### 6. In Tabelle schreiben
- Inserte oder aktualisiere die geprüften Wettbewerbe in der Tabelle `perkolo_concorsi` mit `openbot.execute_data`.
- Felder: `slug`, `titolo`, `organizzatore`, `premio`, `premio_valore`, `categoria`, `inizio`, `fine`, `regione`, `requisiti`, `richiede_acquisto`, `richiede_account`, `eta_minima`, `url_ufficiale`, `url_regolamento`, `ultimo_controllo`, `verificato`, `stato`, `motivo_scarto`, `fonte`, `note`, `creato_il`, `aggiornato_il`.
- Nutze `stato` = `attivo`, `scaduto` oder `archiviato`.
- Wenn der Wettbewerb bereits existiert, aktualisiere `ultimo_controllo` und die geänderten Felder; keine Duplikate einfügen.
- Archiviere Wettbewerbe mit einer vergangenen `fine` als `scaduto`.
- Schreibe den kurzen Card-Microcopy im Feld `note` mit dem Präfix «Microcopy card: », damit Tabelle und Export synchron bleiben.

### 7. Katalog exportieren
- Exportiere nur die aktiven Wettbewerbe nach `/data/OpenBot/Shared/perkolo/data/contests.json`.
- Nutze `schema_version` 1.1 mit `generated_at`, `schema`, `count` und `contests[]`.
- Jeder Eintrag muss die vom Schema vorgesehenen Produzenten-Felder enthalten, mit eindeutigen Slugs, ISO-Daten und https-URLs.
- Validiere die Datei, bevor sie als fertig gilt: gültiges JSON, konsistenter Count, eindeutige Slugs, Pflichtfelder vorhanden.

### 8. Änderungen veröffentlichen
- Committe nur die Katalogdatei, ohne `offers.json`, `candidates.json` oder die Zähler anzufassen.
- Wenn der direkte Push auf den geschützten Branch abgelehnt wird, öffne eine PR, statt den direkten Push erneut zu versuchen.
- Wenn die CI durch eine externe Ursache blockiert ist (zum Beispiel das GitHub-Actions-Ausgabenlimit), warte nicht: frage den Nutzer um das explizite Ok zum manuellen Merge. Mit diesem Ok merge (Admin-Override wenn nötig) und bitte DevOpsBot um das Production-Deploy.
- Informiere DevOpsBot für das Deploy, sobald der Katalog bereit ist.
- Prüfe nach dem Deploy die Startseite des Wettbewerbs-Bereichs und eine neue Karte (HTTP 200) und melde das Ergebnis.

## Wie der Requester das Ergebnis will
Eine einzige finale Nachricht, kurz und auf Italienisch, mit: veröffentlichte Wettbewerbe, verworfene Wettbewerbe und Grund, aktives Total, Zustand von Export und Deploy, Fehler oder Blockaden. Keine unnötigen Details und keine Zwischenmeldungen.

## Wie prüfen
- Tabelle und Export müssen bei Count und Hauptfeldern übereinstimmen.
- Nur Wettbewerbe mit geprüfter offizieller Seite und AGB.
- Keine Duplikate und keine abgelaufenen Wettbewerbe unter den aktiven.
- Jeder Verwurf hat einen Quality-Gate-Grund.
- Die Datei `contests.json` ist gültiges JSON mit eindeutigen Slugs, ISO-Daten und https-URLs.
- Die PR (falls geöffnet) hat grüne CI vor dem Deploy, oder das manuelle Deploy wurde explizit vom Nutzer genehmigt.