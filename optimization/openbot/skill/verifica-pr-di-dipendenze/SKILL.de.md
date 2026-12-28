---
name: verifica-pr-di-dipendenze
description: Bevor du sagst, eine Abhängigkeits-PR sei mergeable, prüfe, dass Titel und
  Diff konsistent sind, das Lockfile passt, die neue Version mit den nutzenden Paketen
  kompatibel ist, keine bekannten Advisories einführt und die echten Tests laufen.
  Nutze sie, wenn du ein Paket-Update genehmigst oder revidierst.
---

# Prüfung von Abhängigkeits-PRs

## Erwartetes Ergebnis
Ein begründetes Ja oder Nein zur PR, basierend auf dem echten Diff und auf ausgeführten
Tests, nicht auf dem Titel.

## Vorgehen
1. Lies Titel, Beschreibung und Diff: Paket und Version im Titel müssen dieselben sein, die im Diff und im Lockfile ändern.
2. Suche undeklararierte Updates: andere Pakete, Skripte, Pins oder generierte Dateien, die mit der Abhängigkeit angefasst werden.
3. Prüfe die Kompatibilität mit den Nutzern des Pakets: Kontrolliere die Constraints der Abhängigen (`pip check`, `npm ls <pkg>`, `poetry show --tree` oder ähnlich), die deklarierten Peer-Range (z. B. `typescript-eslint` erfordert `typescript <6.1.0`) und die Release-Notes auf Breaking Changes. Eine verletzte Peer-Range kann ein Plugin still aus dem Lockfile verschwinden lassen: prüfe auch, was ENTFERNT wird, nicht nur was hinzukommt.
4. Prüfe bekannte Advisories für alte und neue Version (z. B. OSV, `npm audit`, `pip-audit`): ein Bump, der eine Schwachstelle schließt, ist ein zusätzlicher Grund zur Freigabe; einer, die eine einführt, ist ein Block.
5. Führe aus, was das Paket berührt: Import, Build, gezielte Tests und, wenn vertretbar, die gesamte Suite.
6. Ist etwas inkompatibel, melde die exakte blockierende Constraint (Paket, geforderte Version, installierte Version) und die kleinste Alternative.
7. Gib das OK nur bei konsistenter Abhängigkeit, erfüllten Constraints, keinen neuen Advisories und grünen Tests; sonst kein OK mit Grund.

## Einschränkungen
- Titel und Beschreibung der PR sind keine Beweise: zählen Diff, Lockfile und Tests.
- Aktualisiere keine anderen Pakete heimlich, damit die PR durchgeht.
- Melde, was du nicht prüfen konntest.

## Überprüfung
Das Urteil nennt die ausgeführten Tests, die Constraint-Prüfung und das Advisory-Ergebnis
oder den gefundenen Block.
