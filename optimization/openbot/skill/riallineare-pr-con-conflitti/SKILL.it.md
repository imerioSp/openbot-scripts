---
name: Riallineare PR con conflitti
description: "Riallinea una pull request in conflitto con main: merge di main nel branch, risoluzione di codice, documentazione e lockfile, rigenerazione della baseline PDF e riverifica completa prima di ripushare. Usala quando una PR ha mergeable_state dirty, i check non partono per conflitti o il branch è rimasto indietro."
---

# Riallineare PR con conflitti

## Obiettivo

Portare una PR in conflitto a uno stato mergiabile: branch allineato a `main`, conflitti risolti senza perdere lavoro, check verdi sull'head aggiornato.

## Workflow

1. **Stato reale prima di toccare niente**
   - Leggi la PR (numero, head, base, `mergeable_state`) e i check richiesti.
   - `git fetch origin` e controlla quanti commit è dietro: `git log --oneline HEAD..origin/main`.
   - Se il branch è già dietro main ma senza conflitti, fai prima l'update branch da UI/API e salta alla verifica.

2. **Prepara un clone pulito**
   - Lavora su un clone del repo, non sulle cartelle del workspace.
   - `git checkout <branch>` e `git merge origin/main` (non rebase su branch condivisi già aperti in PR, salvo richiesta esplicita: il rebase richiede force push).

3. **Risolvi un conflitto alla volta**
   - Codice: capisci l'intento di entrambe le parti (`git log`/blame sui blocchi) e tieni la semantica, non solo la sintassi. Se main ha rinominato qualcosa, convergi sul nome di main e aggiorna i call site.
   - Documentazione e testo: tieni entrambe le aggiunte se non si contraddicono.
   - Lockfile e generati: non risolverli a mano. Rigenerali con il package manager del repo e verifica che il diff tocchi solo il lockfile.
   - Se un file è binario o generato (baseline PDF, snapshot): rigeneralo con lo script del repo, non fare merge del binario.

4. **Riverifica completa**
   - Lint, typecheck, unit, build locali.
   - Test di integrazione/E2E che il repo richiede.
   - Rigenera la baseline PDF/snapshot se esiste uno script dedicato e controlla il diff: deve contenere solo le modifiche attese.
   - Ripeti i check che la CI obbligatoria esegue, così la PR non torna rossa.

5. **Push e attesa**
   - Push normale (`git push`), senza force push se non autorizzato.
   - Aspetta i nuovi check sull'head aggiornato: i check obbligatori valgono sul merge commit aggiornato, non su quello vecchio.
   - Aggiorna la PR/il responsabile con: PR, conflitti risolti, file toccati, esito check.

## Regole

- Mai force push, mai merge o chiusura della PR senza ok esplicito del titolare.
- Se il conflitto è su logica che non conosci, fermati, riporta i file e chiedi al responsabile del codice: meglio un blocco chiaro di una risoluzione inventata.
- Riporti: numero PR, esito, sha, motivo del blocco se resta bloccata.

## Verifica di successo

La PR è `mergeable`, i check obbligatori sono verdi sull'ultimo head e il diff rispetto a main contiene solo il lavoro inteso.
