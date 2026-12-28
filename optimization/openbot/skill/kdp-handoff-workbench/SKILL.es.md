---
name: KDP handoff workbench
description: Prepara y entrega un paquete KDP completo, en versión impresa y
  digital, entre servidores OpenBot usando un único repo GitHub privado
  reutilizable kdp-workbench, con una carpeta por libro y un template. Úsala
  cuando debas entregar a un agente editor en otro servidor o reutilizar el mismo
  espacio para libros futuros.
---

# KDP handoff workbench

## Procedimiento

1. Prepara el paquete en la carpeta de trabajo del libro en dos versiones, impresa y digital, cada una con todos los metadatos necesarios para la carga en Amazon KDP. Para la impresa: interior PDF, portada wrap PDF, previsualización JPG. Para la digital: EPUB y portada ebook JPG; añade AZW3 o MOBI solo si el canal lo requiere. Incluye el manuscrito fuente, metadatos KDP separados por versión y README de entrega. Verifica que cada archivo exista y se abra.
   - Regla: no declares completo un libro con una sola versión, porque el paquete debe poder cargarse tanto como paperback como como ebook.
   - Regla: si se necesita un archivo único, créalo y comprueba que esté presente antes de declarar listo el paquete, porque una falta de archivo bloquea la transferencia.
   - Regla: no insertes credenciales KDP ni tokens en el paquete, porque el repo se compartirá con otro servidor.

2. Elige el canal según la frecuencia y lo que ya es alcanzable desde ambos servidores. Para un traspaso ocasional usa Google Drive; para un flujo repetido usa GitHub privado. Verifica primero `gh auth status` y la disponibilidad del conector Drive. Si los conectores no están claros, pregunta al Configurador cuáles están conectados en ambos servidores.
   - Regla: no elijas un canal solo porque es cómodo en un servidor, porque el otro debe poder leerlo sin nuevas credenciales.

3. Usa un único repo privado `kdp-workbench`, no un repo por libro. Si no existe, créalo desde el esqueleto del workbench; si existe, clónalo o actualízalo.
```bash
gh auth status
gh repo create kdp-workbench --private --source . --push
# se esiste già
gh repo clone <owner>/kdp-workbench
cd kdp-workbench
git pull
```
   - Regla: mantén el repo privado, porque los PDF, los EPUB y los metadatos no están destinados al público.

4. Mantén esta estructura:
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
   - Regla: una carpeta por libro con slug estable, porque el otro agente debe localizar el paquete sin ambigüedad.
   - Regla: mantén en la misma carpeta las dos versiones y sus respectivos metadatos, porque el otro agente debe entregar el libro completo sin buscar archivos en otro sitio.

5. Para cada libro nuevo copia `books/_template/` a `books/<slug>/`, rellena los archivos, añade el paquete y actualiza la tabla del README principal con slug, título, `book_id`, estado, versiones presentes y archivos a descargar.
```bash
cp -R books/_template 'books/<slug>'
# aggiungi i file del libro
git add 'books/<slug>' README.md
git commit -m 'Aggiungi <slug> al workbench KDP'
git push
```
   - Regla: actualiza el README principal en el mismo commit, porque el otro servidor decide qué descargar leyéndolo.
   - Regla: actualiza el template y el README del workbench cuando cambia el formato del paquete, por ejemplo con la adición de la versión digital, porque los libros futuros deben nacer completos.

6. Escribe en `books/<slug>/README.md` el mensaje de entrega para pegar en el chat con el agente editor: qué contiene el paquete en ambas versiones, qué archivos y metadatos debe mostrar antes de la carga y qué no debe hacer. No publiques ni cargues en KDP.
   - Regla: pide al otro agente que te muestre archivos y metadatos del impreso y del digital antes de continuar, porque el traspaso es una entrega, no una autorización para publicar.

7. En el servidor receptor autentica GitHub con `gh auth login` o una deploy key de solo lectura, luego clona o actualiza el workbench y abre la carpeta del libro.
```bash
gh auth status
gh repo clone <owner>/kdp-workbench
cd kdp-workbench
git pull
ls -l 'books/<slug>'
```
   - Regla: usa acceso de solo lectura cuando el otro servidor solo debe descargar, porque reduce el riesgo de modificaciones accidentales.

8. Entrega: abre un chat con el agente editor, pega el mensaje de `books/<slug>/README.md` y espera a que muestre archivos y metadatos de ambas versiones. Si el canal es Drive, sube la carpeta, compártela en lectura y pasa el enlace.
   - Regla: no inicies agentes de otra instancia de OpenBot, porque desde aquí no son controlables; el traspaso se hace con mensaje y enlace.
   - Regla: si falta una versión o un metadato, corrige, revalida y vuelve a entregar, porque un paquete incompleto no está listo.

## Cómo quiere el resultado
Un único workbench privado y reutilizable, con una carpeta por libro y un template para los libros futuros. Cada libro está completo solo con versión impresa y digital, cada una con sus metadatos. El README principal es el índice; cada libro tiene su README con el mensaje de entrega. Sin credencial en el repo, ninguna publicación en KDP.

## Verificación
- `gh repo view <owner>/kdp-workbench --json visibility,name` devuelve `PRIVATE`.
- `git status` está limpio y `git log -1` muestra el commit del libro.
- `ls -l 'books/<slug>'` enumera las dos versiones: interior PDF, portada PDF/JPG, EPUB, portada ebook, manuscrito, metadatos y README.
- Valida los PDF y el EPUB antes de la entrega:
```bash
qpdf --check 'books/<slug>/interno.pdf'
qpdf --check 'books/<slug>/copertina.pdf'
pdfinfo 'books/<slug>/interno.pdf'
pdfinfo 'books/<slug>/copertina.pdf'
epubcheck 'books/<slug>/libro.epub'
```
- `sha256sum 'books/<slug>'/*` (o un manifest en el libro) coincide en los dos servidores.
- En el servidor receptor el clon contiene la carpeta y el README principal la enumera.
- Los metadatos están completos para ambas versiones y ningún archivo contiene credenciales.