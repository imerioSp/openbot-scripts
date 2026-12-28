---
name: ripristino-agente-eliminato
description: Rekreiert einen irrtümlich gelöschten Agenten mit demselben Profil, Modell und Zugriffen, stellt Routinen und Skills wieder her und erklärt, was nicht wiederherstellbar ist. Nutze sie, wenn ein Agent gelöscht wurde und ohne inkompatible Routinen zu reaktivieren wiederhergestellt werden muss.
---

# Wiederherstellung eines gelöschten Agenten

## Vorgehen
1. **Identifiziere den gelöschten Agenten.** Nutze die vom Nutzer gelieferte id; fehlt sie, suche im Event-Log nach Name und Besitzer. Sind die Ergebnisse mehrdeutig, stelle eine einzige Klärungsfrage. Regel: erkläre keine Chats, Dateien oder Memories als wiederherstellbar, denn die Löschung ist endgültig.
2. **Rekreiere den Agenten.** Kopiere Profil, Beschreibung, Modell/Provider und Zugriffe/Konnektoren vom alten Agenten. Prüfe die Konfiguration des neuen Agenten, bevor du weitermachst. Regel: ändere weder Modell noch Berechtigungen, sonst ist es keine äquivalente Wiederherstellung.
3. **Stelle die Routinen aus dem Event-Log der Datenbank wieder her.** Filtere die Events nach der alten id und rekonstruiere die Routinen. Regel: erfinde keine fehlenden Routinen; enthält das Log sie nicht, erkläre es.
4. **Weise die Skills neu zu.** Die geteilte Bibliothek bleibt intakt: weise die bekannten neu zu; ist die exakte Liste nicht wiederherstellbar, weise die für die Rolle am besten geeigneten zu und sag es. Regel: präsentiere die Auswahl nicht als die Original-Liste.
5. **Rekreiere die Routinen pausiert und prüfe die Kompatibilität.** Prüfe vor der Aktivierung Betriebssystem, Shell und Pfade gegenüber dem Host. Regel: aktiviere keine für ein anderes System geschriebene Routine (z. B. PowerShell und Windows-Pfade auf einem Linux-Server), denn sie würde fehlschlagen oder könnte falsche Daten verschieben/löschen; schlage vor, sie anzupassen, oder lasse sie pausiert.
6. **Führe einen leichten Check aus.** Weise dem neuen Agenten eine kurze Aufgabe mit nur-Lesen zu, um Umgebung und Modell zu bestätigen. Regel: keine Änderung während des ersten Checks.
7. **Melde dem Nutzer in einer einzigen Nachricht.** Listet rekreierte Routinen, neu zugewiesene Skills, Verlorenes und offene Entscheidungen (anpassen oder pausiert lassen). Regel: keine Keys oder Secret-Werte im Résumé.

## Wie das Ergebnis aussehen muss
Kurz, auf Italienisch, handlungsorientiert: was wiederhergestellt wurde, was nicht wiederherstellbar ist, was der Nutzer entscheiden muss. Verspreche keine vollständige Wiederherstellung, wenn sie nicht vollständig ist.

## Verifikation
- Der Agent existiert mit äquivalentem Profil, Modell und Zugriffen.
- Die wiederhergestellten Routinen sind vorhanden, pausiert und bereits für OS/Shell geprüft.
- Die geteilten Skills sind zugewiesen.
- Der Nutzer hat ein einziges Résumé mit deklarierten Verlusten und nächsten Entscheidungen erhalten.
