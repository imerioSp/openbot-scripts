---
name: Sichere Python-Paket-Updates
description: "Aktualisierte gemeinsame Python-Pakete sicher: kartiere die
  Abhängigkeiten stromaufwärts, aktualisiere nur, wenn sie kompatibel bleiben,
  stelle bei Bruch sofort wieder her und schließe mit sauberem Import und pip check
  ab. Wenn ein Paket installiert, aber unvollständig erscheint, reinstalliere das
  ergänzende Paket mit den fehlenden Dateien zusammen. Nutze sie, wenn der Nutzer
  das Update oder die Reparatur installierter Python-Pakete genehmigt."
---

# Sichere Python-Paket-Updates

## Vorgehen

1. **Grenze das Perimeter ab.** Prüfe die genutzte Umgebung (`python3 -m pip --version`, `python3 -c "import sys; print(sys.prefix)"`) und behalte die Liste der vom Nutzer genehmigten Pakete. Arbeite auf der Benutzerumgebung oder dem virtualenv der Anwendung.
   - Niemals `sudo` oder Systempakete, außer auf ausdrückliche Bitte.
   - Ein Paket pro Schritt: so weißt du, welches ein Problem verursacht hat.

2. **Fotografiere den Ist-Zustand.** Sichere das Freeze in einem genehmigten temporären Ordner: `python3 -m pip freeze > /tmp/opencode/pip-freeze-$(date +%F-%H%M).txt`. Führe für jeden Kandidaten `python3 -m pip show <pkg>` aus und notiere Version, `Requires` und `Required-by`.
   - Die exakt notierte Version ist der Wiederherstellungspunkt: ohne ihn ist der Rollback ein Ratespiel.

3. **Kartiere die Abhängigkeiten.** Führe `python3 -m pip check` aus, um vorhandene Konflikte zu sehen. Lies für jeden Kandidaten die Pakete, die ihn benötigen, und ihre Grenzen: `python3 -c "from importlib.metadata import requires; print(requires('<pkg>'))"` auf den Abhängigen.
   - Setzt ein Abhängiger eine inkompatible Obergrenze, aktualisiere nicht: melde die Blockade und warte.

4. **Trockenlauf.** Führe `python3 -m pip install --dry-run --upgrade --upgrade-strategy only-if-needed <pkg>` aus und lies die Liste der Pakete und Versionen, die berührt würden, inklusive der mitgezogenen.
   - Würde der Dry-run auch nicht genehmigte Pakete berühren, halt an und bitte um Bestätigung.
   - Prüfe vor einem Update einer von einer Anwendung genutzten Bibliothek die Imports ihres Codes (z. B. `Icon` aus `mcp.types`): nutzt der Code die API der installierten Version, aktualisiere sie nicht und erkläre, dass sie bei dieser Version bleibt.

5. **Aktualisiere.** Führe `python3 -m pip install --upgrade --upgrade-strategy only-if-needed <pkg>` aus, nachdem du in einer Zeile erklärt hast, was du gleich änderst.

6. **Verifiziere nach jedem Update.**
   - `python3 -m pip check`
   - importiere jedes abwärts gelistete Modul aus `Required-by`: `python3 -c "import <modulo>; print(<modulo>.__version__)"`
   - führe einen minimalen Test der Funktion aus, die das Paket nutzt (ein kurzer Befehl der Anwendung oder ein Sekunden-Script)
   - läuft die Anwendung, prüfe die Logs auf neue Tracebacks
   - Gehe nicht zum nächsten Paket über, solange diese Prüfungen nicht bestehen.

7. **Repariere unvollständige Installationen.** Wirkt ein Paket installiert, fehlen aber Dateien (z. B. `fastmcp` ohne `fastmcp/__init__.py`), identifiziere das ergänzende Paket, das sie enthält (z. B. `fastmcp-slim`), und reinstalliere beide mit `uv` in derselben Umgebung.
   - Bestandene Imports reichen nicht: teste nach der Reparatur den echten Start der App oder des Servers und den vollständigen Test erneut, und prüfe dann die resultierende Version der beteiligten Pakete.

8. **Stelle beim ersten Fehler wieder her.** Fehlen Imports, Tests oder `pip check`, reinstalliere sofort die vorherige Version: `python3 -m pip install '<pkg>==<vorherige-version>'`, und wiederhole die Prüfungen aus Schritt 6.
   - Lass die Umgebung nicht kaputt, um « zu sehen, ob sie sich repariert ».
   - Reicht die Wiederherstellung nicht aus, reinstalliere die vom gespeicherten Freeze berührten Pakete und melde den Vorfall.

9. **Schließe mit der globalen Verifikation.** `python3 -m pip check` muss sauber sein, alle Hauptmodule müssen importieren und, wenn es einen Startbefehl gibt, führe ihn einige Sekunden aus. Lösche die erstellten temporären Dateien und behalte das Freeze, falls es nützlich sein kann.

## Wie du das Ergebnis übergibst
- Kurze Tabelle: Paket, vorherige → neue (oder wiederhergestellte) Version, Ergebnis.
- Eine Zeile pro blockiertem Paket, mit dem Grund (z. B. « erfordert < X ») und wann es aktualisiert werden kann.
- Schließe mit dem Endergebnis: sauberer `pip check` und ohne Fehler importierte Module.

## Regeln
- Zeige niemals Schlüssel oder Geheimnisse, auch wenn die Pakete Provider betreffen.
- Deinstalliere oder entferne keine Umgebungen, um einen Konflikt zu lösen: aktualisiere, reinstalliere oder stelle wieder her.
- Ein Sprung auf eine große Version ist eine separate Änderung: bitte um Genehmigung, bevor du sie anwendest.
