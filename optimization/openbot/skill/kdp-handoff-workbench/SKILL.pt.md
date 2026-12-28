---
name: KDP handoff workbench
description: Prepara e entrega um pacote KDP completo, em versão impressa e
  digital, entre servidores OpenBot usando um único repo GitHub privado
  reutilizável kdp-workbench, com uma pasta por livro e um template. Usa-a quando
  tiveres de entregar a um agente editor noutro servidor ou reutilizar o mesmo
  espaço para livros futuros.
---

# KDP handoff workbench

## Procedimento

1. Prepara o pacote na pasta de trabalho do livro em duas versões, impressa e digital, cada uma com todos os metadatos necessários para o upload na Amazon KDP. Para a impressa: interior PDF, capa wrap PDF, pré-visualização JPG. Para a digital: EPUB e capa ebook JPG; adiciona AZW3 ou MOBI apenas se o canal o exigir. Inclui o manuscrito fonte, metadados KDP separados por versão e README de entrega. Verifica que cada ficheiro exista e abra.
   - Regra: não declares um livro completo com uma só versão, porque o pacote tem de poder ser carregado tanto como paperback como como ebook.
   - Regra: se for necessário um arquivo único, cria-o e confere que esteja presente antes de declarares o pacote pronto, porque um arquivo em falta bloqueia a transferência.
   - Regra: não insiras credentials KDP ou tokens no pacote, porque o repo será partilhado com outro servidor.

2. Escolhe o canal consoante a frequência e o que já é acessível a partir de ambos os servidores. Para uma transferência ocasional usa o Google Drive; para um fluxo repetido usa um GitHub privado. Verifica primeiro `gh auth status` e a disponibilidade do conector Drive. Se os conectores não estiverem claros, pergunta ao Configurador quais estão ligados em ambos os servidores.
   - Regra: não escolhas um canal apenas porque é cómodo num servidor, porque o outro tem de o poder ler sem novas credentials.

3. Usa um único repo privado `kdp-workbench`, não um repo por livro. Se não existir, cria-o a partir do esqueleto do workbench; se existir, clona-o ou atualiza-o.
```bash
gh auth status
gh repo create kdp-workbench --private --source . --push
# se esiste già
gh repo clone <owner>/kdp-workbench
cd kdp-workbench
git pull
```
   - Regra: mantém o repo privado, porque os PDFs, os EPUBs e os metadados não são destinados ao público.

4. Mantém esta estrutura:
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
   - Regra: uma pasta por livro com slug estável, porque o outro agente tem de encontrar o pacote sem ambiguidade.
   - Regra: mantém na mesma pasta as duas versões e os respetivos metadados, porque o outro agente tem de entregar o livro completo sem procurar ficheiros noutro lado.

5. Para cada livro novo copia `books/_template/` para `books/<slug>/`, preenche os ficheiros, adiciona o pacote e atualiza a tabela do README principal com slug, título, `book_id`, estado, versões presentes e ficheiros a descarregar.
```bash
cp -R books/_template 'books/<slug>'
# aggiungi i file del libro
git add 'books/<slug>' README.md
git commit -m 'Aggiungi <slug> al workbench KDP'
git push
```
   - Regra: atualiza o README principal no mesmo commit, porque o outro servidor decide o que descarregar ao lê-lo.
   - Regra: atualiza o template e o README do workbench quando o formato do pacote muda, por exemplo com a adição da versão digital, porque os livros futuros têm de nascer completos.

6. Escreve em `books/<slug>/README.md` a mensagem de entrega para colar no chat com o agente editor: o que o pacote contém em ambas as versões, que ficheiros e metadatos ele deve mostrar antes do upload e o que não deve fazer. Não publiques nem carregues no KDP.
   - Regra: pede ao outro agente que te mostre os ficheiros e metadatos do impresso e do digital antes de continuar, porque a transferência é uma entrega, não uma autorização para publicar.

7. No servidor recetor autentica o GitHub com `gh auth login` ou uma deploy key de só leitura, depois clona ou atualiza o workbench e abre a pasta do livro.
```bash
gh auth status
gh repo clone <owner>/kdp-workbench
cd kdp-workbench
git pull
ls -l 'books/<slug>'
```
   - Regra: usa acesso de só leitura quando o outro servidor apenas tem de descarregar, porque reduz o risco de alterações acidentais.

8. Entrega: abre um chat com o agente editor, cola a mensagem de `books/<slug>/README.md` e espera que mostre os ficheiros e metadatos de ambas as versões. Se o canal for Drive, carrega a pasta, partilha-a em leitura e passa o link.
   - Regra: não inicies agentes de outra instância OpenBot, porque daqui não são controláveis; a transferência faz-se com mensagem e link.
   - Regra: se faltar uma versão ou um metadado, corrige, revalida e entrega de novo, porque um pacote incompleto não está pronto.

## Como quer o resultado
Um único workbench privado e reutilizável, com uma pasta por livro e um template para os livros futuros. Cada livro só está completo com versão impressa e digital, cada uma com os seus metadados. O README principal é o índice; cada livro tem o seu README com a mensagem de entrega. Nenhuma credential no repo, nenhuma publicação KDP.

## Verificação
- `gh repo view <owner>/kdp-workbench --json visibility,name` devolve `PRIVATE`.
- `git status` está limpo e `git log -1` mostra o commit do livro.
- `ls -l 'books/<slug>'` lista as duas versões: interior PDF, capa PDF/JPG, EPUB, capa ebook, manuscrito, metadados e README.
- Valida os PDFs e o EPUB antes da entrega:
```bash
qpdf --check 'books/<slug>/interno.pdf'
qpdf --check 'books/<slug>/copertina.pdf'
pdfinfo 'books/<slug>/interno.pdf'
pdfinfo 'books/<slug>/copertina.pdf'
epubcheck 'books/<slug>/libro.epub'
```
- `sha256sum 'books/<slug>'/*` (ou um manifest no livro) coincide nos dois servidores.
- No servidor recetor o clone contém a pasta e o README principal lista-a.
- Os metadados estão completos para ambas as versões e nenhum ficheiro contém credentials.