---
name: PDF/UA accessibili da Markdown
description: "Produce PDF/UA-1 taggati e accessibili a partire da file Markdown:
  didascalie reali, heading coerenti, tabelle con Scope, span lang inline,
  segnalibri e metadati. Usala quando devi generare PDF accessibili multilingua
  e validarli con veraPDF, qpdf e pdfinfo."
---

# Procedura

1. **Leggi solo le fonti indicate** (Markdown delle lingue richieste e file dei requisiti a11y). Apri la sezione con le note PDF/UA e ignora le altre cartelle.
2. **Togli il frontmatter YAML** prima di qualsiasi conversione, altrimenti viene stampato in cima al PDF.
3. **Converti il Markdown in HTML** conservando gli span `lang` inline per le parti in altra lingua. Se il convertitore non li supporta, fermati e segnalalo invece di perdere la marcatura.
4. **Costruisci le didascalie prima della conversione** del Markdown: dopo la conversione `<strong>` è già `<span class="strong">` e la regex non scatta più. Avvolgi la didascalia in un vero `<caption>` con `break-inside: avoid`, così la tabella se la porta dietro anche a cavallo di pagina.
5. **Non normalizzare gli heading a posteriori**: un H4 che segue un H2 resta H4, altrimenti la gerarchia dei segnalibri mente.
6. **Marca le celle di intestazione** con `/Scope Col` o `/Scope Row` secondo l'orientamento della tabella: senza Scope lo screen reader non annuncia l'intestazione.
7. **Gestisci il sottotitolo** unendolo all'H1 come `Span`: in PDF/UA-1 non esiste un tag sottotitolo standard, e un P separato spezza il titolo.
8. **Genera il PDF** (reportlab o fpdf) su A4, con `lang` corretto (es. it-IT, en-US), metadati titolo, autore e lingua, tag H1-H4, liste, tabelle, paragrafi e outline costruito dalla gerarchia dei titoli con testi leggibili.
9. **Mantieni i prompt come testo copiabile**: nessun ritorno a capo rigido, altrimenti il testo copiato si altera.
10. **Valida** con `veraPDF ua1`, `qpdf --check` e `pdfinfo` (deve risultare Tagged: yes); apri il PDF e controlla che didascalia e tabella siano sulla stessa pagina.

# Regole

- Usa solo strumenti gratuiti/open source; se manca una libreria o un tool, indica quale serve e a cosa, senza aggirare il problema.
- veraPDF può finire in una directory temporanea e non essere permanente: verifica all'inizio che sia disponibile.
- Non pubblicare, non spendere, non contattare terzi.

# Risultato atteso

Consegna i PDF nei percorsi richiesti più lo script/sorgente rigenerabile, e un breve report: cosa è taggato e verificato, cosa non è stato possibile verificare (es. prova con lettore di schermo reale se il server non lo consente), quali tool mancavano.
