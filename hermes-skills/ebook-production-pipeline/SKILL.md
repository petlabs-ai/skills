---
name: ebook-production-pipeline
description: "Use when building an ebook file set for publishing."
version: 1.0.0
author: Nous Research
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [ebook, docx, epub, pdf, kdp, publishing, reportlab, python-docx]
    category: creative
    related_skills: [ebook-profit-playbook, docx, pdf]
---

# Ebook Production Pipeline

## When to Use

Load this when turning a finished manuscript (DOCX, TXT, MD, or extracted text) into publishable files: a KDP-ready DOCX, an EPUB, a PDF proof, a cover, and the packaging decisions. Also load it before troubleshooting an EPUB that will not validate or a DOCX whose outline is empty.

Pair with `ebook-profit-playbook` for the commercial decisions (title, blurb, price, launch). This skill is the mechanics.

## Architecture: one content model, three renderers

Do not hand-build each format. Build a single typed content model once, then render it three ways.

```
source file  ->  extract.py  ->  content.json  ->  render_docx.py
                                            ->  render_epub.py
                                            ->  render_pdf.py
```

Block types that cover almost every nonfiction book:

| Type | Fields | Notes |
|---|---|---|
| `h1` / `h2` | `text` | Chapter and section headings |
| `p` | `text` | Body paragraph |
| `bullets` / `numbers` | `items[]` | Lists |
| `script` | `lines[]` | Boxed, shaded, monospace — for letters, emails, templates the reader copies |
| `table` | `rows[][]` | First row is the header |
| `pagebreak` | — | Collapse these before rendering |
| `titlepage` / `copyright` / `toc` / `about` | — | Special blocks each renderer handles itself |

Keep the extraction idempotent: re-running the pipeline after an edit must reproduce the whole book.

## DOCX (python-docx)

- **Always apply the real heading styles** — `doc.add_paragraph(style="Heading 1")`, then override the run's font/size/colour. Direct formatting alone produces a file with an empty navigation pane and no outline. Configure `doc.styles["Heading 1"]` as well so inherited attributes are right.
- Page setup for a trade paperback: 6×9 in, 0.8 in side margins, 0.85 in top, 0.7 in bottom, plus a small gutter.
- Use `section.different_first_page_header_footer = True` so the title page has no running header.
- Shading and borders need raw XML: `w:shd` on `w:pPr`/`w:tcPr`, `w:pBdr` for a left rule. Write helpers; you will use them for every script box and table header.
- Dot-leader TOC: add a right-aligned tab stop with `WD_TAB_LEADER.DOTS` and put a tab before the page number.
- `List Bullet` / `List Number` styles work, but numbering may continue across separate lists — check it.

## EPUB (hand-built zip)

Structure: `mimetype` (first entry, **stored uncompressed**), `META-INF/container.xml`, `OEBPS/content.opf`, `OEBPS/nav.xhtml`, `OEBPS/toc.ncx`, `OEBPS/styles/styles.css`, `OEBPS/text/*.xhtml`, `OEBPS/cover.png`.

- **`&nbsp;` is not a valid XML entity.** Use `&#160;`. Any other named HTML entity will fail the same way; only `&amp; &lt; &gt; &quot; &apos;` are predefined in XML.
- **Relative paths are per-file.** A stylesheet at `OEBPS/styles/styles.css` is `../styles/styles.css` from `OEBPS/text/ch01.xhtml` but `styles/styles.css` from `OEBPS/nav.xhtml`. Getting this wrong produces an EPUB that validates structurally but renders unstyled.
- Supply both `nav.xhtml` (EPUB 3) and `toc.ncx` (EPUB 2 fallback); most readers still consult the NCX.
- Validate before delivering: parse every `.xhtml`/`.opf`/`.ncx` with `xml.etree`, then resolve every `href`/`src` against the zip and assert the target exists. Both checks catch silent breakage.

## PDF (reportlab)

- **`canvas.Canvas` always writes a PDF**, whatever the output extension. To make a PNG, use PIL, or rasterise the PDF with pypdfium2.
- Live table of contents: subclass `BaseDocTemplate`, implement `afterFlowable` to call `self.notify("TOCEntry", (level, text, self.page))` for each heading, add a `TableOfContents` flowable with `levelStyles` and `dotsMinLevel = 0`, then build with **`doc.multiBuild(story)`** — a single `build()` yields an empty TOC.
- **Bullets extract as `(cid:127)`.** `\u2022` in a base-14 Type1 font has no usable ToUnicode mapping, so copy-paste and text-to-speech get garbage. Prefix the text with an en dash (`\u2013`) and a hanging indent instead.
- **Consecutive `PageBreak` flowables create blank pages.** Track a `last_break` flag and emit a break only when the previous flowable was not itself a break. The same problem exists in python-docx with `add_page_break()`.
- Keep the cover image inside the text frame: frame height is `page_height - top_margin - bottom_margin`. A 6×9 page with 0.85/0.7 in margins gives ~7.45 in; a 7 in tall image plus a spacer will spill and produce a blank page.

## Checklist before delivery

- [ ] DOCX validates (`docx_validate.py`), heading outline is populated, word count sanity-checked
- [ ] EPUB: every XML part parses, every href/src resolves, `mimetype` first and stored
- [ ] PDF: no `(cid:` anywhere in the extracted text, TOC page numbers populated, no blank pages
- [ ] Cover is a real PNG (check with PIL) and legible at 100 px wide
- [ ] Manuscript spot-checked in the final files, not just the source

## Pitfalls

- Never trust a file extension — verify the actual format. A reportlab "PNG" is a PDF.
- Do not duplicate content between the manuscript and an appendix. If the author already has a source list, do not add a second one.
- Preserve the author's voice in the body; add new material only in front matter, appendices, and a short about page.
- A legal-adjacent book needs a real not-legal-advice disclaimer on the copyright page and ideally in the description.
- Static TOCs (no page numbers) are safer across converters than Word TOC fields; use a live TOC in the PDF proof and a static one in the DOCX.
