---
name: Google-Konnektoren über Composio
description: "Erzeugt Composio-Autorisierungslinks (connect.composio.dev/link/...) um Gmail, Google Drive und YouTube ohne Browser zu verbinden, mit kurzer Ablaufzeit und Aktivierungsprüfung; verwaltet mehrere getrennte Konten pro Adresse."
---

# Google-Konnektoren über Composio

## Verfahren
1. Erzeuge für jeden angeforderten Dienst (Gmail, Google Drive, YouTube) und für jedes Konto einen Composio-Link `connect.composio.dev/link/...` über das Composio-Verbindungstool.
   - Versuche nicht, die Autorisierung über den Browser abzuschließen: die Google-Seite darf nur vom Nutzer geöffnet werden.
2. Sende alle Links in einer einzigen Nachricht, aufgeführt nach Dienst und Konto. Gib die Ablaufzeit an (innerhalb von 10 Minuten): ein abgelaufener Link muss neu erzeugt werden, nicht wiederverwendet.
3. Bitte den Nutzer, jeden Link mit dem richtigen Google-Konto zu autorisieren und nach jeder Autorisierung mit „erledigt“ zu antworten.
4. Prüfe nach jeder Bestätigung sofort mit dem Composio-Tool, ob der Konnektor aktiv ist. Bestätige, welche Konten aktiv sind, bevor du es für abgeschlossen erklärst.
5. Erzeuge für jedes Konto nach dem ersten neue eigene Links.
   - Weise keine Aliase zu: der Konnektor akzeptiert sie nicht; Konten werden über die Adresse unterschieden.
   - Wiederverwende keine Links bereits verbundener Konten (jede Autorisierung gilt für nur ein Konto).
   - Bitte um Bestätigung, welches Konto nach der Autorisierung aktiv ist.
6. Räume nach jeder Prüfung mit dem Composio-Tool die in „pending“ verbliebenen Verbindungen auf (ungutzte Links bleiben pending und verwirren den Zustand).
7. Am Ende erfolgt die Nutzung direkt über den Konnektor, ohne den Browser zu öffnen.

## Einschränkungen
- Keine Secrets im Chat.
- Erkläre nicht „verbunden“ ohne Composio-Prüfung.

## Überprüfung
- Jeder Konnektor ist im Composio-Zustand aktiv.
- Der Nutzer hat das richtige Konto für jede Verbindung bestätigt.
- Konten über die Adresse identifiziert, ohne Aliase.
- In „pending“ verbliebene Verbindungen entfernt.
