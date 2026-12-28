---
name: repository-threat-model
description: Produit un modèle de menace de sécurité applicative fondé sur le dépôt, avec actifs, frontières, chemins d'abus, priorités et mitigations. À n'utiliser que lorsque la modélisation des menaces est explicitement demandée.
---

<!-- Modified by OpenBot from OpenAI's security-threat-model skill. See NOTICE.txt. -->

# Modèle de menace du dépôt

Construis le modèle à partir des preuves du dépôt plutôt que d'une checklist générique. Établis les composants dans le périmètre, les hypothèses de déploiement, les points d'entrée, les stores de données, les intégrations externes et les frontières de confiance. Sépare le comportement d'exécution du développement et de l'outillage CI.

Identifie les actifs qui portent le risque et les capacités de l'attaquant plausibles pour l'environnement indiqué. Note aussi les non-capacités significatives de l'attaquant pour ne pas surestimer la gravité.

Décris un petit ensemble de chemins d'abus concrets. Pour chacun, relie un objectif de l'attaquant à un point d'entrée, une frontière traversée, un actif affecté, des contrôles existants et l'impact résultant. Classe-le selon une vraisemblance et un impact qualitatifs avec une brève justification.

Ne demande que le contexte manquant qui modifierait matériellement le périmètre ou le classement. Marque explicitement les hypothèses non résolues. Recommande les mitigations au composant ou à la frontière où elles appartiennent, distingue les contrôles existants du travail proposé, et préfère des changements spécifiques aux conseils génériques.

Termine en vérifiant que chaque point d'entrée important et chaque frontière de confiance sont représentés et que chaque affirmation architecturale peut être retracée jusqu'aux preuves du dépôt.
