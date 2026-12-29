---
name: "Pause/ripristino cron repo"
description: "Mette in pausa o ripristina i trigger schedulati (cron `schedule`) dei workflow GitHub Actions su uno o più repo, completando commit, push e PR dove serve, in un solo giro. Usala quando l'utente chiede di sospendere o riattivare i cron di un repo."
---

# Pause/ripristino cron repo

Un solo lavoro: applicare la pausa o il ripristino dei trigger `schedule` sui repo indicati, fino a GitHub effettivo. Una modifica solo locale non è fatta.

## Flusso (per ogni repo)

1. **Inventario.** Con `gh` (o GitHub MCP) elenca i file workflow con un blocco `on: schedule`. Se il repo è archivio o altra organizzazione, usa il remote giusto.
2. **Modifica.** Per la pausa: commenta il blocco `schedule` (lasciando attivo `workflow_dispatch` se presente) o rimuovi solo la voce `cron`, con un commento `# PAUSATO <data>` per il ripristino. Non toccare mai trigger non-schedulati (push, PR, dispatch).
3. **Effetto reale.** Commit con messaggio `chore: pausa cron` (o `ripristino cron`), push su main, oppure PR se il repo lo richiede. Se il push è negato, apri PR e segnalo, non lasciare il commit locale.
4. **Verifica.** Rileggi i file su GitHub dopo il push e/o usa l'API dei workflow per confermare che non restano trigger `schedule` attivi (in pausa) o che sono tornati (in ripristino). Conta i cron residui e riportali.
5. **Report per repo.** Una riga a repo: repo, file toccati, commit/PR, cron attivi residui, esito.

## Anti-lavori

- Non chiedere conferma per il push: la richiesta esplicita dell'utente è l'approvazione.
- Non toccare altri file dei workflow né segreti.
- Non lasciare mai modifiche locali senza push o PR: il task si chiude solo con lo stato verificato su GitHub.
