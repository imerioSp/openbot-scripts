---
name: KDP handoff workbench
description: Prepara e passa un pacchetto KDP completo, in versione cartacea e
  digitale, tra server OpenBot usando un unico repo GitHub privato
  riutilizzabile kdp-workbench, con una cartella per libro e un template. Usala
  quando devi consegnare a un agente pubblicatore su un altro server o riusare
  lo stesso spazio per libri futuri.
---

# KDP handoff workbench

## Procedura

1. Prepara il pacchetto nella cartella di lavoro del libro in due versioni, cartacea e digitale, ciascuna con tutti i metadati necessari al caricamento su Amazon KDP. Per la cartacea: interno PDF, copertina wrap PDF, anteprima JPG. Per la digitale: EPUB e copertina ebook JPG; aggiungi AZW3 o MOBI solo se il canale lo richiede. Includi manoscritto sorgente, metadati KDP separati per versione e README di consegna. Verifica che ogni file esista e si apra.
   - Regola: non dichiarare completo un libro con una sola versione, perché il pacchetto deve essere caricabile sia come paperback sia come ebook.
   - Regola: se serve un archivio unico, crealo e controlla che sia presente prima di dichiarare pronto il pacchetto, perché un archivio mancante blocca il trasferimento.
   - Regola: non inserire credenziali KDP o token nel pacchetto, perché il repo sarà condiviso con un altro server.

2. Scegli il canale in base alla frequenza e a ciò che è già raggiungibile da entrambi i server. Per un passaggio occasionale usa Google Drive; per un flusso ripetuto usa GitHub privato. Verifica prima `gh auth status` e la disponibilità del connettore Drive. Se i connettori non sono chiari, chiedi a Configuratore quali sono collegati su entrambi i server.
   - Regola: non scegliere un canale solo perché è comodo su un server, perché l'altro deve poterlo leggere senza nuove credenziali.

3. Usa un unico repo privato `kdp-workbench`, non un repo per libro. Se non esiste, crealo dallo scheletro del workbench; se esiste, clonalo o aggiornalo.
```bash
gh auth status
gh repo create kdp-workbench --private --source . --push
# se esiste già
gh repo clone <owner>/kdp-workbench
cd kdp-workbench
git pull
```
   - Regola: mantieni il repo privato, perché i PDF, gli EPUB e i metadati non sono destinati al pubblico.

4. Mantieni questa struttura:
```
kdp-workbench/
├── README.md
└── books/
    ├── _template/
    │   ├── README.md
    │   └── metadati-kdp.md
    └── <slug>/
        ├── README.md
        ├── manoscritto.md
        ├── interno.pdf
        ├── copertina.pdf
        ├── copertina.jpg
        ├── libro.epub
        ├── copertina-ebook.jpg
        └── metadati-kdp.md
```
   - Regola: una cartella per libro con slug stabile, perché l'altro agente deve individuare il pacchetto senza ambiguità.
   - Regola: tieni nella stessa cartella le due versioni e i rispettivi metadati, perché l'altro agente deve consegnare il libro completo senza cercare file altrove.

5. Per ogni nuovo libro copia `books/_template/` in `books/<slug>/`, riempi i file, aggiungi il pacchetto e aggiorna la tabella del README principale con slug, titolo, `book_id`, stato, versioni presenti e file da scaricare.
```bash
cp -R books/_template 'books/<slug>'
# aggiungi i file del libro
git add 'books/<slug>' README.md
git commit -m 'Aggiungi <slug> al workbench KDP'
git push
```
   - Regola: aggiorna il README principale nello stesso commit, perché l'altro server decide cosa scaricare leggendolo.
   - Regola: aggiorna template e README del workbench quando cambia il formato del pacchetto, per esempio con l'aggiunta della versione digitale, perché i libri futuri devono nascere completi.

6. Scrivi in `books/<slug>/README.md` il messaggio di consegna da incollare nella chat con l'agente pubblicatore: cosa contiene il pacchetto in entrambe le versioni, quali file e metadati deve mostrare prima del caricamento e cosa non deve fare. Non pubblicare e non caricare su KDP.
   - Regola: chiedi all'altro agente di mostrarti file e metadati di cartaceo e digitale prima di procedere, perché il passaggio è una consegna, non un'autorizzazione a pubblicare.

7. Sul server ricevente autentica GitHub con `gh auth login` o una deploy key di sola lettura, poi clona o aggiorna il workbench e apri la cartella del libro.
```bash
gh auth status
gh repo clone <owner>/kdp-workbench
cd kdp-workbench
git pull
ls -l 'books/<slug>'
```
   - Regola: usa accesso in sola lettura quando l'altro server deve solo scaricare, perché riduce il rischio di modifiche accidentali.

8. Consegna: apri una chat con l'agente pubblicatore, incolla il messaggio di `books/<slug>/README.md` e attendi che mostri file e metadati di entrambe le versioni. Se il canale è Drive, carica la cartella, condividila in lettura e passa il link.
   - Regola: non avviare agenti di un'altra istanza OpenBot, perché da qui non sono controllabili; il passaggio avviene con messaggio e link.
   - Regola: se manca una versione o un metadato, correggi, rivalida e riconsegna, perché un pacchetto incompleto non è pronto.

## Come vuole il risultato
Un unico workbench privato e riutilizzabile, con una cartella per libro e un template per i libri futuri. Ogni libro è completo solo con versione cartacea e digitale, ognuna con i suoi metadati. Il README principale è l'indice; ogni libro ha il suo README con il messaggio di consegna. Nessuna credenziale nel repo, nessuna pubblicazione KDP.

## Verifica
- `gh repo view <owner>/kdp-workbench --json visibility,name` restituisce `PRIVATE`.
- `git status` è pulito e `git log -1` mostra il commit del libro.
- `ls -l 'books/<slug>'` elenca le due versioni: interno PDF, copertina PDF/JPG, EPUB, copertina ebook, manoscritto, metadati e README.
- Valida i PDF e l'EPUB prima della consegna:
```bash
qpdf --check 'books/<slug>/interno.pdf'
qpdf --check 'books/<slug>/copertina.pdf'
pdfinfo 'books/<slug>/interno.pdf'
pdfinfo 'books/<slug>/copertina.pdf'
epubcheck 'books/<slug>/libro.epub'
```
- `sha256sum 'books/<slug>'/*` (o un manifest nel libro) coincide sui due server.
- Sul server ricevente il clone contiene la cartella e il README principale la elenca.
- I metadati sono completi per entrambe le versioni e nessun file contiene credenziali.
