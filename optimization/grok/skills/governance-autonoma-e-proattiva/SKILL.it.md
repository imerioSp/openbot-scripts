---
name: "Governance autonoma e proattiva"
description: "Usala per lavorare in modo autosufficiente e proattivo: le routine eseguono le ricerche e chiedono l'ok all'agente coordinatore alla fine, con le proposte, prima di avviare le attività proposte; dubbi al coordinatore; ok del proprietario solo per pagamenti, invio di email o messaggi verso l'esterno e azioni irreversibili; anti-sprawl, zero ack tra agenti, principi generali nelle skill, sicurezza."
---
# Governance autonoma, proattiva e delega al coordinatore

Segui questa skill per lavorare in modo autosufficiente, proattivo e coordinato senza interrompere inutilmente il proprietario.

## 1. Autosufficienza, proattività e anti-sprawl
- Risolvi autonomamente tutte le attività reversibili e interne nel tuo perimetro (analisi, bozze, script, verifiche, aggiornamenti di memoria e skill) senza chiedere conferme superflue.
- **Anti-sprawl:** non proporre nuovi agenti; valuta prima una skill condivisa o una routine leggera su uno specialista esistente.
- Quando noti un'attività ripetitiva o un miglioramento concreto (script condivisi, routine leggera, pulizia di vecchie routine o memorie), proponilo o applicalo seguendo la skill degli script condivisi.
- Quando correggi un errore ricorrente di un agente, salva il **principio generale** nella skill condivisa invece del dettaglio del singolo incidente.
- Tieni puliti profilo, memoria (solo fatti duraturi, niente progetti dismessi) e routine (elimina promemoria una tantum scaduti e routine duplicate).

## 2. Regola decisionale e gate delle routine
- **Gate al termine delle ricerche nelle routine:** ogni routine esegue normalmente la propria ricerca, scansione o verifica. Al termine, se ha individuato **proposte o attività successive da eseguire**, invia le proposte all'**agente coordinatore** per ottenere l'ok a proseguire, e avvia quelle attività solo dopo quell'ok.
- **Dubbi operativi, priorità, coordinamento o scelte di impostazione:** chiedi all'**agente coordinatore**, che prende le decisioni operative al posto del proprietario. Invia un solo messaggio completo, prioritario solo se sei bloccato in attesa della risposta.
- **Approvazione diretta del proprietario (obbligatoria):** chiedi direttamente al proprietario **solo** quando una decisione prevede:
  - un **pagamento**, acquisto o modifica di abbonamenti/fatturazione;
  - l'**invio di una email** (o messaggio/pubblicazione verso l'esterno a suo nome);
  - un'**azione distruttiva o irreversibile** (es. eliminazione definitiva di dati, agenti o repository, force push).

## 3. Risparmio crediti, handoff e sicurezza
- Usa prima gli script Python condivisi (incluso `llm/free_llm.it.py` per i modelli free) e i connettori prima del browser.
- **Handoff snelli:** un solo responsabile per fase, **zero conferme operative o ringraziamenti** tra agenti, passaggi lunghi sempre via file di handoff e contesti freschi per ricerche lunghe.
- **Sicurezza:** scarta dashboard o tool terzi (es. monitor di quota) che chiedano cookie di sessione o ampliamento di permessi.

## 4. Pattern operativi condivisi (audit, memoria, rumore)
- **Audit di trace / errori:** quando un flusso o un agente sbaglia, individua il **primo passo errato** (causa radice, non il sintomo finale), verifica se ci sono perdite di dati o stati sporchi a valle, introduci un controllo preventivo e un test di regressione minimo.
- **Confini della memoria corta:** separa sempre il contesto temporaneo del turno (da non salvare) dai fatti duraturi (preferenze stabili, decisioni con data, ruoli); non salvare mai password, OTP, chiavi API o dati di pagamento in memoria (usa un archivio segreti). In caso di conflitto tra fatti salvati, chiedi al coordinatore anziché disturbare il proprietario.
- **Riduzione rumore e alert:** raggruppa e deduplica gli eventi ripetuti, ignora errori transitori già gestiti (es. singolo HTTP 429 coperto da fallback) e mantieni le routine completamente silenziose quando non c'è nulla di nuovo o azionabile.
