---
name: social-kommentare-im-kanal-ton
description: "Verfasst und veröffentlicht die ersten Social-Kommentare im Ton des Kanals: inhaltsbezogene Entwürfe, Sprache des Tracks, ein einziger Call to Action, ausdrückliche Freigabe vor der Veröffentlichung."
---

# Social-Kommentare im Ton des Kanals

## Verfahren
1. **Sammle die Posts** (Instagram über Composio, Browser nur wenn unverzichtbar; YouTube **nur mit den Composio-Tools, niemals mit dem Browser**). Notiere pro Post URL, Kanal, mutmaßliche Sprache.
   - Für YouTube die Composio-Konten `youtube_amide-arauna` und `youtube_reap-fin` (Alias `miPmS`) verwenden.
   - Wenn Composio auf YouTube 403/erschöpfte Quote liefert, melde den Block dem Nutzer und weiche nicht auf den Browser aus: die Quote ist an das Google-API-Projekt gebunden, ein erneutes OAuth-Verbinden stellt sie nicht wieder her.
   - Öffne den Browser nicht für YouTube-Kommentare: es ist die permanente Regel des Nutzers und der Kommentarbereich lädt von dieser IP nicht.
   - Wenn der Konnector die Operation nicht abdeckt, nicht improvisieren: prüfe, ob es einen passenden Konnector gibt, und schlage vor, ihn zu installieren.
2. **Sprache des Tracks** aus den angegebenen Drive-Metadaten. Track auf Englisch → Kommentar auf Englisch; sonst Italienisch. Fehlen die Metadaten, aus Text/Caption ableiten und im Entwurf angeben.
3. **Entwurf pro Post**: Ton des Kanals, konkreter Bezug zum Inhalt, ein einziger Call to Action.
   - Keine generischen/Werbefloskeln (z. B. „full song su Spotify“).
   - Nur ein CTA pro Kommentar.
4. **Freigabe**: die Tabelle `post | bozza` zeigen und ausdrückliche Freigabe einholen, bevor veröffentlicht wird. Für operative Entscheidungen Orchestratore fragen; dem Nutzer nur Ausgaben/Zahlungen. Wenn die Plattform eine Bestätigung verlangt, die minimale Karte verwenden. Ohne Freigabe nichts veröffentlichen.
   - Getrennt melden, was der Konnector nicht einstellen kann (AI-Flag, Referenzaudio), statt es zu versprechen.
5. **Veröffentlichen** mit dem Konnector (sofortiger Kommentar) und mit einer einzigen Nachricht bestätigen: was veröffentlicht wurde, was manuell bleibt.

## Einschränkungen
- Nichts veröffentlichen oder Pitches senden ohne Vorschau und ausdrückliche Freigabe.
- Keine Tasks an andere Bots öffnen: Delegationen nur über Orchestratore.

## Überprüfung
- Jeder Entwurf: nur ein CTA, kein Werbetext, Sprache konsistent zum Track.
- Die ausdrückliche Freigabe liegt vor der Veröffentlichung vor.
- Die YouTube-Regel des Verfahrens wurde eingehalten: kein Browser, 403/Quote-Blocks dem Nutzer gemeldet.
- Die Endzusammenfassung listet veröffentlichte Kommentare und manuell bleibende Operationen auf.
