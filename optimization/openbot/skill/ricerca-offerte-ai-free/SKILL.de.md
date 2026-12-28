---
name: Ricerca offerte AI free
description: "Sucht regelmäßig Aktionen, Free-Tiers und Codes für AI-Modelle (Reasoning, Coding, Video, Bilder) auf offiziellen Quellen, Reddit und MCP-Konnektoren, prüft die Preise und bewertet, ob die Provider der Agenten aktualisiert werden müssen. Nutze sie, wenn du die Angebotssuche-Routine ausführen oder ein fehlerhaftes Modell ersetzen musst."
---

# Vorgehen

1. **Setze die Suche.** Suche aktive Angebote für kostenlose AI-Modelle, die für Agenten nützlich sind (Reasoning, Coding, Vision, Bilder, Video) auf offiziellen Quellen, Reddit und verfügbaren MCP-Konnektoren (Modelkataloge, Aggregatoren, Integrationsplattformen). Nutze zuerst den Katalog mnfst/awesome-free-llm-apis (webfetch auf https://raw.githubusercontent.com/mnfst/awesome-free-llm-apis/main/README.md) : Listen permanenter Gratis-Provider, RPM/RPD/TPD-Limits und Base URL, um Präsenz und Liste der Gratis-Modelle zu prüfen. Dann Websuche und Konnektoren für neuere Angebote; öffne den Browser nur, wenn der Konnektor nicht ausreicht. Regel : behandle Reddit als Hinweis und nicht als Beweis, denn Angebote ändern sich und Posts altern.

2. **Sammle für jeden Kandidaten** Provider, enthaltene Modelle, Limits und Kontingent, Reset, Konto-Anforderungen (Alter, Karte, Verifizierung), wer das Free Tier gewährt, Ablauf oder Trial, API-Kompatibilität und erlaubte Nutzungsart. Öffne immer die offizielle Preis-/Free-Tier-Seite und die Dokumentation. Regel : prüfe den Preis auf der offiziellen Seite und vertraue nicht allein dem `free`-Tier, denn es kann entfernt werden oder eine Pay-per-Use-Liste zeigen.

3. **Klassifiziere das Angebot** : echter Free, Trial, Plan mit Kartenanforderung, Einmal-Rabatt oder Abonnement. Unterscheide, was via API nutzbar ist, von Abonnements für Menschen. Regel : wirf oder markiere als ausgeschlossen, was keine API für Agenten ist, denn es ist nicht integrierbar.

4. **Bewerte die Eignung** : Zuverlässigkeit des Providers, Stabilität des Kontingents, Privatsphäre (Drittanbieter), Latenz, Qualität für Reasoning/Coding/Vision/Bilder/Video und Konfigurationsaufwand. Weise eine Rolle zu : primär, Fallback oder zusätzlicher Pool. Regel : ohne echten Nachweis schlage ein Angebot als Fallback und nicht als primär vor, denn Stabilität ist nicht garantiert.

5. **Prüfe den aktuellen Zustand** vor der Änderung : konfigurierte Provider und Modelle, vorhandene Keys (ohne ihren Wert zu lesen), aktuelle Fehler. Liefert ein genutztes Modell rate limit, overload oder credit exhausted, wechsle zum aktuellen Fallback und melde die Substitution. Regel : `model unavailable` weist oft auf einen Key oder Provider hin, nicht auf das Modell, also prüfe beides.

6. **Frage das OK, bevor du Konten oder Keys anfasst.** Erstelle keine Konten, klebe keine Keys in den Chat, nutze das sichere Formular. Fehlt ein Key, erkläre, wie man ihn bekommt, und halte an. Regel : schlage Konten oder Keys nur mit dem ausdrücklichen OK des Nutzers vor, denn es sind seine Aktionen.

7. **Wende nur das Angenommene an** : aktualisiere die Provider- und Modellkonfiguration der Agenten mit dem verfügbaren Konfigurationstool und mache dann einen kurzen Testaufruf. Kann das Modell lange Turns blockieren, nutze es nur für kurze, isolierte Tasks und speichere Teilergebnisse bei jedem Schritt in einer Datei. Regel : blockiert ein Turn, wiederhole nicht dieselbe Anfrage in derselben Session ; öffne eine neue Session oder wechsle zu einem funktionierenden Free, denn der blockierte Kontext entblockt sich nicht von selbst.

8. **Schließe die Runde ab** : gibt es nichts Neues und keine Fehler, tu nichts weiter ; sonst melde in einer einzigen Nachricht Angebote, Bewertung, Aktionen und Blockaden.

# Wie der Nutzer das Ergebnis will

- Knappe Antwort auf Italienisch, mit einer Tabelle : Angebot, was es gibt, Agenten/Nutzer, Quelle.
- Nur verifizierte Angebote : unterscheide klar echter Free, Trial und Pläne mit Kartenanforderung ; zeige, was nicht verifiziert wurde.
- Für jede Aktion : was getan wurde, was auf OK wartet, welcher Key oder welches Konto nötig ist (nie der Key-Wert).
- Gab es eine Substitution wegen eines Fehlers, zeige das ersetzte Modell und den verwendeten Fallback.
- Eine einzige Nachricht ; kein Rauschen, wenn es keine Neuigkeiten gibt.

# Wie man prüft

- Jedes Angebot hat eine offizielle URL und der Preis wurde dort gelesen.
- Die Klassifikation (free/trial/Karte/Abonnement) ist explizit.
- Keine Konfiguration ohne OK geändert ; kein Key erscheint im Chat.
- Wurde ein langer Turn unterbrochen, existieren Teildateien und eine neue Session oder ein Fallback wurde genutzt.
- Gibt es keine Neuigkeiten oder Fehler, lautet die finale Antwort `nessuna azione`.
