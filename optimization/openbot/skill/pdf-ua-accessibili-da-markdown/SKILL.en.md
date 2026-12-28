---
name: Accessible PDF/UA from Markdown
description: "Produce tagged, accessible PDF/UA-1 documents from Markdown files: real captions, consistent headings, tables with Scope, inline lang spans, bookmarks and metadata. Use when you need to generate multilingual accessible PDFs and validate them with veraPDF, qpdf and pdfinfo."
---

# Procedure

1. **Read only the indicated sources** (Markdown of the requested languages and a11y requirement files). Open the section with PDF/UA notes and ignore the other folders.
2. **Strip the YAML frontmatter** before any conversion, otherwise it gets printed at the top of the PDF.
3. **Convert Markdown to HTML** preserving inline `lang` spans for parts in another language. If the converter does not support them, stop and report instead of losing the markup.
4. **Build captions before conversion** of Markdown: after conversion `<strong>` is already `<span class="strong">` and the regex no longer fires. Wrap the caption in a real `<caption>` with `break-inside: avoid`, so the table carries it even across a page break.
5. **Do not normalize headings after the fact**: an H4 following an H2 stays H4, otherwise the bookmark hierarchy lies.
6. **Mark header cells** with `/Scope Col` or `/Scope Row` according to table orientation: without Scope the screen reader does not announce the header.
7. **Handle the subtitle** by merging it into the H1 as a `Span`: in PDF/UA-1 there is no standard subtitle tag, and a separate P splits the title.
8. **Generate the PDF** (reportlab or fpdf) on A4, with correct `lang` (e.g. it-IT, en-US), title, author and language metadata, H1-H4 tags, lists, tables, paragraphs and an outline built from the heading hierarchy with readable text.
9. **Keep prompts as copyable text**: no hard line breaks, otherwise copied text is altered.
10. **Validate** with `veraPDF ua1`, `qpdf --check` and `pdfinfo` (must show Tagged: yes); open the PDF and check that caption and table are on the same page.

# Rules

- Use only free/open source tools; if a library or tool is missing, indicate which is needed and why, without working around the problem.
- veraPDF may end up in a temporary directory and not be permanent: verify at the start that it is available.
- Do not publish, spend or contact third parties.

# Expected result

Deliver the PDFs at the requested paths plus the regenerable script/source, and a short report: what is tagged and verified, what could not be verified (e.g. real screen reader test if the server does not allow it), which tools were missing.
