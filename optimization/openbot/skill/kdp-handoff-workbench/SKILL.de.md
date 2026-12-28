---
name: KDP-Übergabe-Workbench
description: Bereitet ein vollständiges KDP-Paket in Print- und Digitalversion vor
  und übergibt es zwischen OpenBot-Servern über ein einziges wiederverwendbares
  privates GitHub-Repo kdp-workbench, mit einem Ordner pro Buch und einem Template.
  Nutze sie, wenn du einen Publikationsagenten auf einem anderen Server bedienen
  oder denselben Raum für künftige Bücher wiederverwenden musst.
---

# KDP-Übergabe-Workbench

## Vorgehen

1. Bereite das Paket im Arbeitsordner des Buches in zwei Versionen, Print und Digital, jede mit allen für den Upload auf Amazon KDP nötigen Metadaten. Für Print: Innen-PDF, Wrap-Cover-PDF, JPG-Vorschau. Für Digital: EPUB und Ebook-Cover JPG; füge AZW3 oder MOBI nur hinzu, wenn der Kanal es verlangt. Inklusive das Quellmanuskript, getrennte KDP-Metadaten pro Version und ein Übergabe-README. Prüfe, dass jede Datei existiert und öffnet.
   - Regel: deklariere kein Buch als komplett mit nur einer Version, denn das Paket muss sowohl als Paperback als auch als Ebook hochladbar sein.
   - Regel: Wird ein einziges Archiv benötigt, erstelle es und prüfe seine Existenz, bevor du das Paket als fertig meldest, denn ein fehlendes Archiv blockiert die Übertragung.
   - Regel: keine KDP-Zugangsdaten oder Token ins Paket einfügen, denn das Repo wird mit einem anderen Server geteilt.

2. Wähle den Kanal nach Häufigkeit und danach, was von beiden Servern aus bereits erreichbar ist. Für eine gelegentliche Übergabe Google Drive; für einen wiederholten Fluss ein privates GitHub. Prüfe zuerst `gh auth status` und die Verfügbarkeit des Drive-Konnektors. Sind die Konnektoren unklar, frage den Configurador, welche auf beiden Servern verbunden sind.
   - Regel: wähle keinen Kanal nur, weil er auf einem Server bequem ist, denn der andere muss ihn ohne neue Zugangsdaten lesen können.

3. Nutze ein einziges privates Repo `kdp-workbench`, kein Repo pro Buch. Existiert es nicht, erstelle es aus dem Gerüst des Workbenches; existiert es, klone es oder aktualisiere es.
```bash
gh auth status
gh repo create kdp-workbench --private --source . --push
# se esiste già
gh repo clone <owner>/kdp-workbench
cd kdp-workbench
git pull
```
   - Regel: halte das Repo privat, denn PDFs, EPUBs und Metadaten sind nicht für die Öffentlichkeit bestimmt.

4. Behalte diese Struktur bei:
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
   - Regel: ein Ordner pro Buch mit stabilem Slug, damit der andere Agent das Paket eindeutig findet.
   - Regel: halte beide Versionen und ihre jeweiligen Metadaten im selben Ordner, damit der andere Agent das Buch komplett übergeben kann, ohne anderswo nach Dateien zu suchen.

5. Kopiere für jedes neue Buch `books/_template/` nach `books/<slug>/`, fülle die Dateien, füge das Paket hinzu und aktualisiere die Tabelle des Haupt-README mit Slug, Titel, `book_id`, Status, vorhandenen Versionen und herunterzuladenden Dateien.
```bash
cp -R books/_template 'books/<slug>'
# aggiungi i file del libro
git add 'books/<slug>' README.md
git commit -m 'Aggiungi <slug> al workbench KDP'
git push
```
   - Regel: aktualisiere das Haupt-README im selben Commit, denn der andere Server entscheidet beim Lesen, was er lädt.
   - Regel: aktualisiere Template und README des Workbenches, wenn sich das Paketformat ändert, etwa durch Hinzukommen der Digitalversion, damit künftige Bücher komplett entstehen.

6. Schreibe in `books/<slug>/README.md` die Übergabemitteilung zum Einkleben im Chat mit dem Publikationsagenten: was das Paket in beiden Versionen enthält, welche Dateien und Metadaten er vor dem Upload zeigen muss und was er nicht tun soll. Nicht veröffentlichen und nicht auf KDP hochladen.
   - Regel: bitte den anderen Agenten, vor dem Fortfahren Print- und Digital-Dateien und -Metadaten zu zeigen, denn die Übergabe ist eine Lieferung, keine Publish-Erlaubnis.

7. Authentifiziere auf dem empfangenden Server GitHub mit `gh auth login` oder einem Read-only-Deploy-Key, klone oder aktualisiere dann den Workbench und öffne den Buchordner.
```bash
gh auth status
gh repo clone <owner>/kdp-workbench
cd kdp-workbench
git pull
ls -l 'books/<slug>'
```
   - Regel: nutze Read-only-Zugriff, wenn der andere Server nur laden soll, das senkt das Risiko versehentlicher Änderungen.

8. Übergabe: öffne einen Chat mit dem Publikationsagenten, klebe die Mitteilung aus `books/<slug>/README.md` ein und warte, bis er Dateien und Metadaten beider Versionen zeigt. Ist der Kanal Drive, lade den Ordner hoch, teile ihn mit Lesezugriff und gib den Link weiter.
   - Regel: starte keine Agenten einer anderen OpenBot-Instanz, denn von hier sind sie nicht steuerbar; die Übergabe erfolgt per Nachricht und Link.
   - Regel: Fehlt eine Version oder ein Metadatum, korrigiere, validiere neu und liefere erneut, denn ein unvollständiges Paket ist nicht bereit.

## Gewünschte Form des Ergebnisses
Ein einziges privates, wiederverwendbares Workbench, mit einem Ordner pro Buch und einem Template für künftige Bücher. Ein Buch ist nur mit Print- und Digitalversion komplett, jede mit ihren Metadaten. Das Haupt-README ist der Index; jedes Buch hat sein README mit der Übergabemitteilung. Keine Zugangsdaten im Repo, keine KDP-Veröffentlichung.

## Prüfung
- `gh repo view <owner>/kdp-workbench --json visibility,name` liefert `PRIVATE`.
- `git status` ist sauber und `git log -1` zeigt den Commit des Buches.
- `ls -l 'books/<slug>'` listet beide Versionen: Innen-PDF, Cover PDF/JPG, EPUB, Ebook-Cover, Manuskript, Metadaten und README.
- Validiere die PDFs und das EPUB vor der Übergabe:
```bash
qpdf --check 'books/<slug>/interno.pdf'
qpdf --check 'books/<slug>/copertina.pdf'
pdfinfo 'books/<slug>/interno.pdf'
pdfinfo 'books/<slug>/copertina.pdf'
epubcheck 'books/<slug>/libro.epub'
```
- `sha256sum 'books/<slug>'/*` (oder ein Manifest im Buch) stimmt auf beiden Servern überein.
- Auf dem empfangenden Server enthält der Klon den Ordner und das Haupt-README listet ihn auf.
- Die Metadaten sind für beide Versionen vollständig und keine Datei enthält Zugangsdaten.