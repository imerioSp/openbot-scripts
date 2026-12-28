---
name: KDP handoff workbench
description: Prepare and hand off a complete KDP package, in print and
  digital edition, between OpenBot servers using a single reusable private GitHub
  repo, kdp-workbench, with one folder per book and a template. Use it
  when you have to deliver to a publishing agent on another server or reuse
  the same space for future books.
---

# KDP handoff workbench

## Procedure

1. Prepare the package in the book's working folder in two versions, print and digital, each with all the metadata needed for uploading to Amazon KDP. For print: interior PDF, wrap cover PDF, JPG preview. For digital: EPUB and ebook cover JPG; add AZW3 or MOBI only if the channel requires it. Include the source manuscript, KDP metadata separate per version and a delivery README. Verify that every file exists and opens.
   - Rule: do not declare a book complete with only one version, because the package must be uploadable both as paperback and as ebook.
   - Rule: if a single archive is needed, create it and check that it is present before declaring the package ready, because a missing archive blocks the transfer.
   - Rule: do not include KDP credentials or tokens in the package, because the repo will be shared with another server.

2. Choose the channel based on frequency and on what is already reachable from both servers. For an occasional transfer use Google Drive; for a repeated flow use a private GitHub repo. Verify first `gh auth status` and the availability of the Drive connector. If the connectors are unclear, ask Configuratore which ones are connected on both servers.
   - Rule: do not choose a channel just because it is convenient on one server, because the other must be able to read it without new credentials.

3. Use a single private repo `kdp-workbench`, not one repo per book. If it does not exist, create it from the workbench skeleton; if it exists, clone or update it.
```bash
gh auth status
gh repo create kdp-workbench --private --source . --push
# se esiste già
gh repo clone <owner>/kdp-workbench
cd kdp-workbench
git pull
```
   - Rule: keep the repo private, because the PDFs, the EPUBs and the metadata are not meant for the public.

4. Maintain this structure:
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
   - Rule: one folder per book with a stable slug, because the other agent must locate the package without ambiguity.
   - Rule: keep both versions and their respective metadata in the same folder, because the other agent must deliver the complete book without looking for files elsewhere.

5. For each new book copy `books/_template/` into `books/<slug>/`, fill in the files, add the package and update the main README table with slug, title, `book_id`, status, versions present and files to download.
```bash
cp -R books/_template 'books/<slug>'
# aggiungi i file del libro
git add 'books/<slug>' README.md
git commit -m 'Aggiungi <slug> al workbench KDP'
git push
```
   - Rule: update the main README in the same commit, because the other server decides what to download by reading it.
   - Rule: update the template and the workbench README when the package format changes, for example with the addition of the digital version, because future books must be born complete.

6. Write in `books/<slug>/README.md` the delivery message to paste in the chat with the publishing agent: what the package contains in both versions, which files and metadata it must show before uploading and what it must not do. Do not publish and do not upload to KDP.
   - Rule: ask the other agent to show you the print and digital files and metadata before proceeding, because the handoff is a delivery, not an authorization to publish.

7. On the receiving server authenticate GitHub with `gh auth login` or a read-only deploy key, then clone or update the workbench and open the book's folder.
```bash
gh auth status
gh repo clone <owner>/kdp-workbench
cd kdp-workbench
git pull
ls -l 'books/<slug>'
```
   - Rule: use read-only access when the other server only needs to download, because it reduces the risk of accidental changes.

8. Deliver: open a chat with the publishing agent, paste the message from `books/<slug>/README.md` and wait until it shows the files and metadata of both versions. If the channel is Drive, upload the folder, share it read-only and pass the link.
   - Rule: do not start agents from another OpenBot instance, because from here they cannot be controlled; the handoff happens with message and link.
   - Rule: if a version or a metadata item is missing, fix, revalidate and redeliver, because an incomplete package is not ready.

## How it wants the result
A single private, reusable workbench, with one folder per book and a template for future books. Each book is complete only with print and digital version, each with its own metadata. The main README is the index; each book has its own README with the delivery message. No credentials in the repo, no KDP publication.

## Verification
- `gh repo view <owner>/kdp-workbench --json visibility,name` returns `PRIVATE`.
- `git status` is clean and `git log -1` shows the book commit.
- `ls -l 'books/<slug>'` lists the two versions: interior PDF, cover PDF/JPG, EPUB, ebook cover, manuscript, metadata and README.
- Validate the PDFs and the EPUB before delivery:
```bash
qpdf --check 'books/<slug>/interno.pdf'
qpdf --check 'books/<slug>/copertina.pdf'
pdfinfo 'books/<slug>/interno.pdf'
pdfinfo 'books/<slug>/copertina.pdf'
epubcheck 'books/<slug>/libro.epub'
```
- `sha256sum 'books/<slug>'/*` (or a manifest in the book) matches on the two servers.
- On the receiving server the clone contains the folder and the main README lists it.
- The metadata are complete for both versions and no file contains credentials.
