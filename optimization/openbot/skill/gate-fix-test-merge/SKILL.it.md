---
name: Gate fix, test, merge
description: "Imponi l'ordine fix, test, review, merge su una pull request:
  nessun merge finché la regressione sul nuovo commit non è verde e la review
  positiva non è pubblicata sulla PR. Usala quando coordini review, fix, test e
  merge di una PR, o quando una PR è stata mergiata troppo presto."
---

# Gate fix, test, merge

Obiettivo: una PR arriva in merge solo dopo che i fix sono dentro, la regressione gira sul commit definitivo e la review positiva è pubblicata sulla PR.

## Il gate

1. **Fix**: tutte le correzioni richieste sono pushate. Elenca i commit di fix e chi li ha fatti.
2. **Test**: la CI e la regressione girano sullo SHA dell'ultimo commit del branch. Un run verde su un commit vecchio non vale.
3. **Review**: la review positiva è pubblicata sulla PR su GitHub, non solo riportata in chat.
4. **Merge**: solo se il run verde è su quello SHA, la review è sulla PR e `mergeable_state` è `clean`. Se qualcuno ha pushato dopo, il gate si riapre.
5. Dopo il merge: verifica che main sia verde sul commit di merge.

## Procedura

1. Apri la PR e annota lo SHA head (`git rev-parse HEAD` o la pagina della PR).
2. Confronta lo SHA con quello dell'ultimo run di CI verde. Se non coincidono, aspetta o rilancia.
3. Se ci sono ancora fix in corso, blocca il merge e dillo chiaramente: "merge in attesa dei fix su <X>".
4. Assegna ogni test rosso al responsabile giusto, con l'errore e il file.
5. Prima di chiedere il merge, controlla la PR: se la review positiva esiste solo in chat, non chiedere l'approvazione e falla pubblicare su GitHub, perché PR Approver non può sbloccare ciò che non vede sulla PR.
6. Se l'account MCP coincide con l'autore della PR, GitHub blocca l'auto-approvazione: pubblica la review come `COMMENT` e lascia l'`APPROVE` formale a PR Approver; se nessuna approvazione è registrabile, usa il bypass admin previsto dal ruleset (decisione A2) senza fermare il gate, purché non ci siano review negative.
7. Chiedi il merge squash solo con CI verde e `mergeable_state=clean`; uno stato non pulito indica conflitti o blocchi, quindi fermati e riporta il motivo.
8. Se la PR è già stata mergiata troppo presto: non riaprirla, apri una PR di follow-up con il fix e cita la precedente.
9. Riallinea il branch a main prima dell'ultimo run, non dopo.

## Regole

- Mai "merge poi sistemo": il merge non è un passo di avanzamento.
- Non dichiarare verde senza un run che mostra lo SHA giusto.
- Se il team è in conflitto sul merge, decide il titolare del progetto, non tu.
- Se CodeQL è rosso su un test che verifica un URL, confronta `urllib.parse.urlparse(url).hostname` invece di `"host" in url`, perché il substring match scatta come alert high di sanitizzazione.

## Verifica

- Il run verde riporta lo SHA mergiato.
- La review positiva è visibile sulla PR su GitHub.
- `mergeable_state` è `clean` prima del merge.
- main resta verde dopo il merge.
- Report: PR, SHA, stato di fix, test, review e merge, responsabile di ogni blocco.
