name: triage-jira-myp-veloce
description: "Script pour le triage rapide des issues Jira MYP : lit les issues assignées/non assignées, génère 1 commentaire par bot, met à jour le statut/l'assignataire si le tool le permet. Réutilise la logique déjà écrite dans les outbox de la routine « Triage issue Jira e KDP » (23/12 07:00)."
version: 1

## Procédure

1. **Exécute la routine** à 07:00 Europe/Rome (ou manuellement : `openbot.run_routine triage-jira-myp-veloce`).
2. **Lit les issues Jira** assignées au bot courant en utilisant le tool Jira disponible dans Composio (ou via API si configuré).
3. **Pour chaque issue :**
   - Si status = "To Do" et aucun assignataire : définir l'assignataire sur le bot courant et ajouter le commentaire "🤖 Automated triage: assegnato a bot corrente per revisione".
   - Si status = "In Progress" depuis > 48h sans mises à jour : changer le statut en "Blocked" et ajouter le commentaire "⚠️ Blocco segnalato: nessun aggiornamento da 48h".
   - Si l'issue est déjà triée aujourd'hui : passer (check de la date du run).
4. **Met à jour le statut/l'assignataire** seulement si le tool Jira le permet (permissions check).
5. **Sortie** : imprimer 1 ligne par issue triée : `ID: XXXX - Stato: YYYY - Assegnato a: ZZZZ`.
6. **Ne pas modifier** les issues closes ou en Review sans approbation explicite.

## Contraintes
- Horaire fixe : 07:00 Europe/Rome (avant la routine modèles de 07:40).
- Sortie : maximum 1 ligne par issue triée.
- Tool : Composio Jira (ISP91) ou API key dans le Vault.
- Idempotence : check de la date du run courant avant de modifier.
- Aucune modification d'issues closes/en Review sans approbation d'Imerio.

## Vérification
- Run manuel : `python triage_jira.fr.py` doit imprimer des lignes `ID: XXXX - Stato: YYYY - Assegnato a: ZZZZ`.
- Run planifié : la routine à 07:00 Europe/Rome exécute automatiquement les étapes 2-5.
- Sortie attendue : exemple `IME-123 - Stato: Blocked - Assegnato a: BackendBot`.

## Notes
- Réutilise la logique déjà écrite dans les outbox de la routine « Triage issue Jira e KDP » (23/12 07:00).
- Si le tool Jira n'est pas disponible, signaler « Tool Jira non configurato: salta triage ».
- Budget tokens : minimal (1 call API par issue).