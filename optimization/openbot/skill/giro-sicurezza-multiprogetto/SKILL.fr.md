---
name: "Giro sicurezza multi-progetto"
description: "Audit de sécurité hebdomadaire de tous les projets accessibles : vérifie les policies, les tables sans RLS et les permissions excessives, produit un rapport ok/ko avec tableau, policies, risque et gravité par projet ko."
---

# Giro sicurezza multi-progetto

Un solo lavoro: produrre, per ogni progetto della lista, un report di sicurezza salvato su disco e, dove serve, issue. Un progetto incompleto non blocca gli altri.

## Flusso per progetto (sempre uno alla volta)

1. **Scoperta sorgenti.** Trova la repo/locale del progetto. Se le sorgenti non esistono o la repo è inaccessibile, scrivi subito il report con stato `sorgenti-non-trovate` e motivo, passa al progetto successivo. Mai ri-provare tre volte lo stesso percorso.
2. **Analisi minima garantita.** Per ogni progetto, comunque, esegui: revisione manuale delle superfici esposte (auth, input, dipendenze), `npm audit`/equivalente per l'ecosistema, e scansione statica se configurata. Questo minimo si fa sempre, anche a run lunghi.
3. **Checkpoint.** Salva il report del progetto su disco PRIMA di passare al successivo: `<destinazione>/<progetto>-security.md`. Se il run si interrompe, alla ripresa leggi i report esistenti e riprendi dal primo progetto senza report: mai rifare i progetti già salvati.
4. **Issue con criterio minimo.** Apri una issue solo per anomalie confermate dal codice letto o da un output tool reale, con: progetto, file/linea, severità, rimedio proposto. Niente issue per ipotesi; niente riferimenti a issue già esistenti senza verificarle.
5. **Report e avviso.** Alla fine: contatore per progetto (completo/parziale/non-trovato), lista issue aperte, avviso al coordinatore. Un progetto "superficiale" va dichiarato `parziale`, mai `completo`.

## Anti-lavori

- Non correggere codice: solo analisi e issue.
- Non rilanciare l'intero giro se è bastato un progetto: idempotenza, si riparte dal checkpoint.
- Report concisi: il template è una tabella di rilievi, non un saggio.
