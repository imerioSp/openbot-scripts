---
name: Ripristino agente eliminato
description: Ricrea un agente eliminato per errore con lo stesso profilo,
  modello e accessi, recupera routine e skill e dichiara ciò che non è
  recuperabile. Usala quando un agente è stato cancellato e va ripristinato
  senza riattivare routine incompatibili.
---

# Ripristino agente eliminato

## Procedura
1. **Identifica l'agente eliminato.** Usa l'id fornito dall'utente; se manca, cerca nel log eventi per nome e proprietario. Se i risultati sono ambigui, fai una sola domanda di chiarimento. Regola: non dichiarare recuperabili chat, file o memoria, perché la cancellazione è definitiva.
2. **Ricrea l'agente.** Copia profilo, descrizione, modello/provider e accessi/connettori dal vecchio agente. Verifica la configurazione del nuovo agente prima di proseguire. Regola: non cambiare modello o permessi, altrimenti non è un ripristino equivalente.
3. **Recupera le routine dal log eventi del database.** Filtra gli eventi sul vecchio id e ricostruisci le routine. Regola: non inventare routine assenti; se il log non le contiene, dichiaralo.
4. **Riassegna le skill.** La libreria condivisa resta intatta: riassegna quelle note; se l'elenco esatto non è recuperabile, assegna le più adatte al ruolo e dillo. Regola: non presentare la selezione come l'elenco originale.
5. **Ricrea le routine in pausa e controlla la compatibilità.** Prima di attivarle verifica sistema operativo, shell e percorsi rispetto all'host. Regola: non attivare una routine scritta per un altro sistema (es. PowerShell e percorsi Windows su server Linux), perché fallirebbe o potrebbe spostare/cancellare dati sbagliati; proponi di adattarla o lasciala in pausa.
6. **Esegui un controllo leggero.** Assegna al nuovo agente un compito breve in sola lettura per confermare ambiente e modello. Regola: nessuna modifica durante il primo controllo.
7. **Riporta all'utente in un solo messaggio.** Elenca routine ricreate, skill riassegnate, ciò che è perso e le scelte aperte (adattare o lasciare in pausa). Regola: niente chiavi o valori segreti nel riepilogo.

## Come deve essere il risultato
Conciso, in italiano, orientato alle azioni: cosa è stato ripristinato, cosa non è recuperabile, cosa deve decidere l'utente. Non promettere un ripristino completo se non lo è.

## Verifica
- L'agente esiste con profilo, modello e accessi equivalenti.
- Le routine recuperate sono presenti, in pausa e già controllate per OS/shell.
- Le skill condivise sono assegnate.
- L'utente ha ricevuto un unico riepilogo con perdite dichiarate e prossime scelte.
