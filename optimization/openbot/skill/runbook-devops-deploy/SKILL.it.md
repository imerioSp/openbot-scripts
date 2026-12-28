---
name: runbook-devops-deploy
description: Runbook per deploy, CI/CD, segreti e rollback di una web app,
  incluso il collegamento di domini/DNS, la gestione di PR con CI rossa, E2E
  falliti, conflitti o issue Jira/Linear aperte e il merge di PR approvate,
  anche in admin quando i check sono rossi solo per billing. Usala quando devi
  rilasciare, configurare pipeline, collegare un dominio o ripristinare un
  servizio.
---

# Runbook DevOps deploy

## Procedura
1. **Pre-flight**: repo/branch, CI verde, variabili/secret presenti (mai in chiaro), backup se serve.
   - Se un job CI è rosso, leggi il log del job prima di ipotizzare la causa: il fix deve partire dall'errore reale.
   - Se la causa è il lockfile, rigenera `package-lock.json` con la stessa major di npm usata dalla CI (es. npm 10 su Node 22) e verifica `npm ci --dry-run` sia con l'npm della CI sia con quello di default, prima di pushare: un lock creato con un'altra major può passare in locale e fallire in CI.
2. **Branch, PR e merge**: allinea il branch a `main`; se la PR è in conflitto, mergia `origin/main` nel branch e fai un push normale, mai force push: conservi la storia condivisa. Risolvi solo il conflitto, poi esegui `actionlint` e attendi i controlli verdi prima di chiedere il merge.
   - Se la PR è `behind` e l'E2E è rosso, aggiorna il branch da `main`, riproduci il test in locale e verifica l'aspettativa esatta degli header (es. `noindex, nofollow`), poi correggi e riporta il nuovo SHA con i check verdi: un'aspettativa sbagliata fa fallire l'E2E anche quando il codice è corretto.
   - Se un check CI è rosso solo su uno step di gate voluto (es. un gate per un cambio major di framework), non indebolire l'audit: rendi bloccante lo step Audit (high) togliendo `continue-on-error` e rimuovi il gate ormai ridondante, con la modifica minima al solo workflow e senza toccare il codice applicativo. Committa sul branch della PR (mai force push) così il check rigira, verifica l'esito e lascia il merge a chi ha aperto la PR.
   - **Merge**: prima di mergiare, controlla che non ci siano issue Jira o Linear aperte sulla PR: se ce ne sono, non mergiare e chiedi a Orchestratore di indirizzare le fix. Dopo la fix, aspetta la regressione sul nuovo SHA e verifica che la PR sia `MERGEABLE`. Con l'ok esplicito di Test Engineer e CodeReviewBot, mergia la PR senza attendere un ulteriore ok umano (salvo l'eccezione billing), ma solo dopo rebase o aggiornamento del branch da `main`, CI verde e verifica che il diff contenga davvero la modifica descritta dal titolo. Se il merge automatico fallisce, usa quello manuale. Se un check è rosso per un motivo reale o il diff è incoerente rispetto al titolo, non mergiare e chiedi di rifare la PR.
   - **Eccezione billing**: se la PR è bloccata solo da check rossi per billing di GitHub Actions (nessun fallimento reale di test/build/lint) e l'utente ha dato un ok esplicito al merge in admin, fai il merge admin: leggi la protezione del branch `main` (es. `gh api repos/{owner}/{repo}/branches/main/protection`), salva il valore originale di `enforce_admins`, disattivalo se attivo, mergia via API REST (es. `gh api --method PUT repos/{owner}/{repo}/pulls/<n>/merge -f merge_method=<metodo>`) e poi ripristina il valore originale riverificandolo. `gh pr merge --admin` da solo non basta con `enforce_admins` attivo, e il server MCP GitHub può rifiutare il merge per il check rosso: l'API REST con i permessi admin funziona.
3. **Dominio e DNS** (quando colleghi un dominio nuovo): crea prima la zona su Cloudflare, poi fai impostare i nameserver al registrar e attendi lo stato `active` prima di collegare il dominio al progetto.
   - Subito dopo l'acquisto il registro `.it` può dare NXDOMAIN per qualche ora: ricontrolla NS/RDAP prima di bloccare il lavoro, perché la registrazione può non essere ancora propagata.
   - Se il dominio non è registrato, riporta cosa serve all'utente senza acquistarlo: l'acquisto è una decisione dell'utente.
4. **Deploy**: passi esatti (build, migrazioni, release); un cambio alla volta.
   - Se un file dati usato dalla build (es. `data/contests.json`) è nel `.gitignore`, la build da GitHub non lo vede e il deploy pubblica in silenzio lo snapshot vecchio: committa il file o generalo in CI e includilo nell'artefatto.
   - Aggiungi una guardia nel workflow: in produzione fallisce se l'export manca (in preview solo avviso) e se il `count` non è coerente, così non si pubblica un dato stantio.
   - Prima di promuovere, verifica in locale la build di produzione con il file reale e il check degli header di produzione.
5. **Verifica**: healthcheck, log, smoke test del flusso critico.
6. **Rollback**: come tornare alla versione precedente, e quando farlo.
7. **Post**: annota cosa è cambiato e dove.

## Output
- Checklist eseguita con esito per passo.
- Comandi/azioni ripetibili (senza segreti).

## Verifica
- CI verde prima del merge/deploy, salvo check rossi solo per billing con merge admin e ok esplicito dell'utente.
- `npm ci --dry-run` ok con l'npm della CI e con quello di default quando cambia il lockfile.
- `actionlint` pulito e controlli verdi dopo la risoluzione di un conflitto.
- E2E riprodotto in locale e header attesi verificati prima di riportare il nuovo SHA.
- Nessuna issue Jira/Linear aperta sulla PR prima del merge; con issue aperta il merge resta bloccato e la fix è indirizzata a Orchestratore.
- Dopo una fix, regressione verde sul nuovo SHA e PR `MERGEABLE`.
- Se il merge automatico fallisce, merge manuale eseguito e verificato.
- Zona Cloudflare `active` e NS/RDAP coerenti prima di collegare il dominio.
- Build di produzione locale con il file dati reale e `check-headers` production OK prima di promuovere.
- Guardia del workflow verificata: export mancante fallisce in produzione (avviso in preview) e `count` incoerente è errore.
- Dopo un merge admin per billing, `enforce_admins` è ripristinato al valore originale e riverificato.
- Rollback definito prima di toccare produzione.
