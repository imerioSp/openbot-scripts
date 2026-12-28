---
name: repository-threat-model
description: Erstellt ein repository-basiertes Bedrohungsmodell für die Anwendungssicherheit mit Assets, Grenzen, Missbrauchspfaden, Prioritäten und Gegenmaßnahmen. Nur verwenden, wenn Bedrohungsmodellierung ausdrücklich angefordert wird.
---

<!-- Modified by OpenBot from OpenAI's security-threat-model skill. See NOTICE.txt. -->

# Repository-Bedrohungsmodell

Baue das Modell aus Repository-Evidenz statt aus einer generischen Checkliste. Lege die Components im Scope, Deployments-Annahmen, Einstiegspunkte, Data Stores, externe Integrationen und Trust Boundaries fest. Trenne Laufzeitverhalten von Entwicklung- und CI-Tooling.

Identifiziere die Assets, die das Risiko tragen, und die Angreifer-Fähigkeiten, die für die genannte Umgebung plausibel sind. Halte auch bedeutende Angreifer-Nichtfähigkeiten fest, damit die Schwere nicht überbewertet wird.

Beschreibe eine kleine Menge konkreter Missbrauchspfade. Verbinde für jeden einen Angreifer-Ziel mit einem Einstiegspunkt, einer durchquerten Grenze, einem betroffenen Asset, vorhandenen Controls und der resultierenden Auswirkung. Ordne sie mit qualitativer Wahrscheinlichkeit und Auswirkung mit kurzer Begründung ein.

Frage nur nach fehlendem Kontext, der Scope oder Ranking materiell ändern würde. Markiere ungelöste Annahmen ausdrücklich. Empfiehl Gegenmaßnahmen an der Component oder Grenze, wo sie hingehören, unterscheide vorhandene Controls von proposed work und bevorzuge konkrete Änderungen statt generischer Ratschläge.

Beende mit der Prüfung, dass jeder wichtige Einstiegspunkt und jede Trust Boundary vertreten ist und dass jede Architekturaussage bis zur Repository-Evidenz nachverfolgbar ist.
