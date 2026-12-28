# optimization/openbot/scripts/triage_jira/

> Richiede runtime OpenBot (routine, Mem0/openbot.db dove applicabile).

Triage rapido issue Jira MYP: legge le issue assegnate/non assegnate, genera 1 commento per bot, aggiorna stato/assegnatario se il tool lo permette. Riutilizza la logica della routine "Triage issue Jira e KDP" (23/12 07:00).

## Uso

Eseguito come routine `triage-jira-myp-veloce` alle 07:00 Europe/Rome, oppure manualmente:

```bash
openbot.run_routine triage-jira-myp-veloce
# oppure
python3 optimization/openbot/scripts/triage_jira/triage_jira.it.py
```

### Output atteso

```
IME-123 - Stato: Blocked - Assegnato a: BackendBot
```

### Regole per issue

| Status | Azione |
|---|---|
| `To Do`, nessun assegnatario | assegna al bot corrente, commenta "🤖 Automated triage: assegnato a bot corrente per revisione" |
| `In Progress` da > 48h senza aggiornamenti | cambia in `Blocked`, commenta "⚠️ Blocco segnalato: nessun aggiornamento da 48h" |
| già triageata oggi | salta (check data run) |
| chiuse o In Review | non modificare senza approvazione esplicita |

## Vincoli

- Orario fisso: 07:00 Europe/Rome (prima della routine modelli delle 07:40).
- Output: massimo 1 riga per issue triageata.
- Tool: Composio Jira (ISP91) o API key nel Vault.
- Idempotenza: check data run corrente prima di modificare.

## Note

- Se tool Jira non disponibile, segnala "Tool Jira non configurato: salta triage".
- Budget token: minimo (1 call API per issue).
