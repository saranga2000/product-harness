#!/usr/bin/env python3
"""Convert a Product Harness markdown artifact to a Word (.docx) file.

Standard library only, so it runs anywhere Python 3.8+ does:
    python3 md_to_docx.py INPUT.md OUTPUT.docx [--title "Document title"] [--reader] [--sources evidence/index.md]

--sources PATH appends a Sources table: the rows of an evidence register
(evidence/index.md) for every evidence ID the document cites. Raw evidence
is never included.

--html writes HTML instead of Word (for uploading to Google Docs, which
converts HTML headings, lists and tables into native formatting).

--reader moves working sections (revision notes, checklists, traceability,
self-checks) to an appendix at the end, for readers outside the team.

Handles what the harness writes: YAML front matter (turned into a one-line
note), headings, paragraphs, bullet and numbered lists, tables, block quotes,
code blocks, **bold**, *italic*, `code` and [links](url).
"""
import argparse
import re
import sys
import zipfile
from datetime import datetime, timezone
from xml.sax.saxutils import escape

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def x(text):
    return escape(text, {'"': "&quot;"})


class Doc:
    def __init__(self):
        self.body = []
        self.links = []  # (rId, url)

    # ---- inline -------------------------------------------------------
    INLINE = re.compile(r"(\*\*(.+?)\*\*|`([^`]+)`|\[([^\]]+)\]\(([^)\s]+)\)|(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*]))")

    def runs(self, text, bold=False, italic=False, mono=False):
        out, pos = [], 0
        for m in self.INLINE.finditer(text):
            if m.start() > pos:
                out.append(self.run(text[pos:m.start()], bold, italic, mono))
            if m.group(2) is not None:
                out.extend(self.runs(m.group(2), True, italic, mono))
            elif m.group(3) is not None:
                out.append(self.run(m.group(3), bold, italic, True))
            elif m.group(4) is not None:
                out.append(self.link(m.group(4), m.group(5), bold, italic))
            elif m.group(6) is not None:
                out.extend(self.runs(m.group(6), bold, True, mono))
            pos = m.end()
        if pos < len(text):
            out.append(self.run(text[pos:], bold, italic, mono))
        return "".join(out)

    @staticmethod
    def rpr(bold, italic, mono, color=None, underline=False):
        p = []
        if mono:
            p.append('<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/>')
        if bold:
            p.append("<w:b/>")
        if italic:
            p.append("<w:i/>")
        if color:
            p.append(f'<w:color w:val="{color}"/>')
        if underline:
            p.append('<w:u w:val="single"/>')
        if mono:
            p.append('<w:sz w:val="19"/>')
        return f"<w:rPr>{''.join(p)}</w:rPr>" if p else ""

    def run(self, text, bold=False, italic=False, mono=False):
        if not text:
            return ""
        return f'<w:r>{self.rpr(bold, italic, mono)}<w:t xml:space="preserve">{x(text)}</w:t></w:r>'

    def link(self, label, url, bold, italic):
        if not re.match(r"https?://", url):
            # relative link to another harness file: keep the label, note the file
            return self.run(label, bold, italic) + self.run(f" ({url})", False, True)
        rid = f"rIdL{len(self.links) + 1}"
        self.links.append((rid, url))
        return (f'<w:hyperlink r:id="{rid}"><w:r>{self.rpr(bold, italic, False, "1F4E79", True)}'
                f'<w:t xml:space="preserve">{x(label)}</w:t></w:r></w:hyperlink>')

    # ---- blocks -------------------------------------------------------
    def para(self, text, style=None, indent=None, prefix="", italic=False, keep_next=False):
        ppr = []
        if style:
            ppr.append(f'<w:pStyle w:val="{style}"/>')
        if keep_next:
            ppr.append("<w:keepNext/>")
        if indent is not None:
            ppr.append(f'<w:ind w:left="{indent}" w:hanging="{280 if prefix else 0}"/>')
        pp = f"<w:pPr>{''.join(ppr)}</w:pPr>" if ppr else ""
        self.body.append(f"<w:p>{pp}{self.run(prefix, False, italic)}{self.runs(text, False, italic)}</w:p>")

    def code(self, lines):
        for line in lines or [""]:
            self.body.append('<w:p><w:pPr><w:pStyle w:val="Code"/></w:pPr>'
                             f'{self.run(line, mono=True)}</w:p>')

    def table(self, rows):
        ncol = max(len(r) for r in rows)
        width = 9360 // ncol
        grid = "".join(f'<w:gridCol w:w="{width}"/>' for _ in range(ncol))
        out = ['<w:tbl><w:tblPr><w:tblStyle w:val="HarnessTable"/><w:tblW w:w="5000" w:type="pct"/>'
               '<w:tblLook w:firstRow="1"/></w:tblPr>', f"<w:tblGrid>{grid}</w:tblGrid>"]
        for i, row in enumerate(rows):
            row = row + [""] * (ncol - len(row))
            cells = []
            for cell in row:
                shade = '<w:shd w:val="clear" w:color="auto" w:fill="E7EEF6"/>' if i == 0 else ""
                cells.append(f'<w:tc><w:tcPr><w:tcW w:w="{width}" w:type="dxa"/>{shade}</w:tcPr>'
                             f'<w:p><w:pPr><w:spacing w:before="40" w:after="40"/></w:pPr>'
                             f'{self.runs(cell.strip(), bold=(i == 0))}</w:p></w:tc>')
            hdr = "<w:trPr><w:tblHeader/></w:trPr>" if i == 0 else ""
            out.append(f"<w:tr>{hdr}{''.join(cells)}</w:tr>")
        out.append("</w:tbl>")
        self.body.append("".join(out))
        self.body.append('<w:p><w:pPr><w:spacing w:after="60"/></w:pPr></w:p>')


class HtmlDoc(Doc):
    """Same interface as Doc, emitting HTML for Google Docs import."""

    def run(self, text, bold=False, italic=False, mono=False):
        if not text:
            return ""
        t = x(text)
        if mono:
            t = f'<span style="font-family:Consolas,monospace">{t}</span>'
        if italic:
            t = f"<i>{t}</i>"
        if bold:
            t = f"<b>{t}</b>"
        return t

    def link(self, label, url, bold, italic):
        if not re.match(r"https?://", url):
            return self.run(label, bold, italic) + self.run(f" ({url})", False, True)
        return f'<a href="{x(url)}">{self.run(label, bold, italic)}</a>'

    TAGS = {"Title": "h1", "Heading1": "h2", "Heading2": "h3", "Heading3": "h4"}

    def para(self, text, style=None, indent=None, prefix="", italic=False, keep_next=False):
        if style in self.TAGS:
            tag = self.TAGS[style]
            self.body.append(f"<{tag}>{self.runs(text)}</{tag}>")
        elif style == "ListPara":
            kind = "ul" if prefix.startswith("•") else "ol"
            depth = max(0, (indent or 360) // 360 - 1)
            self.body.append(("list", kind, depth, f"<li>{self.runs(text)}</li>"))
        elif style == "Meta":
            self.body.append(f'<p style="color:#64748b;font-size:9pt">{self.runs(text)}</p>')
        elif style == "Quote":
            self.body.append(f"<blockquote><i>{self.runs(text)}</i></blockquote>")
        else:
            self.body.append(f"<p>{self.runs(text, False, italic)}</p>")

    def code(self, lines):
        self.body.append('<pre style="font-family:Consolas,monospace;background:#f1f5f9">'
                         + x("\n".join(lines)) + "</pre>")

    def table(self, rows):
        out = ['<table border="1" style="border-collapse:collapse">']
        for i, row in enumerate(rows):
            cell = "th" if i == 0 else "td"
            shade = ' style="background:#e7eef6"' if i == 0 else ""
            out.append("<tr>" + "".join(f"<{cell}{shade}>{self.runs(c)}</{cell}>" for c in row) + "</tr>")
        out.append("</table><p></p>")
        self.body.append("".join(out))

    def html(self, title):
        out, stack = [], []  # stack of (kind, depth)
        for item in self.body:
            if isinstance(item, tuple):
                _, kind, depth, li = item
                while stack and stack[-1][1] > depth:
                    out.append(f"</{stack.pop()[0]}>")
                if not stack or stack[-1][1] < depth or stack[-1][0] != kind:
                    if stack and stack[-1][1] == depth:
                        out.append(f"</{stack.pop()[0]}>")
                    out.append(f"<{kind}>")
                    stack.append((kind, depth))
                out.append(li)
            else:
                while stack:
                    out.append(f"</{stack.pop()[0]}>")
                out.append(item)
        while stack:
            out.append(f"</{stack.pop()[0]}>")
        return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{x(title)}</title></head>'
                f'<body style="font-family:Calibri,Arial,sans-serif">{"".join(out)}</body></html>')


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    cells, cur, i = [], "", 0
    while i < len(line):
        if line[i] == "\\" and i + 1 < len(line) and line[i + 1] == "|":
            cur += "|"
            i += 2
            continue
        if line[i] == "|":
            cells.append(cur)
            cur = ""
        else:
            cur += line[i]
        i += 1
    cells.append(cur)
    return [c.strip() for c in cells]


def front_matter(lines):
    meta = {}
    if lines and lines[0].strip() == "---":
        for j in range(1, len(lines)):
            if lines[j].strip() == "---":
                for l in lines[1:j]:
                    if ":" in l:
                        k, v = l.split(":", 1)
                        meta[k.strip()] = v.strip()
                return meta, lines[j + 1:]
    return meta, lines


APPENDIX = re.compile(r"^##\s+(Revision notes|Checklist|Traceability|Self-check|Gate)\b", re.I)


def to_appendix(lines):
    """Move working sections (## level) to an appendix, unchanged apart from heading level."""
    main, moved, cur = [], [], None
    for line in lines:
        if line.startswith("## "):
            cur = moved if APPENDIX.match(line) else main
            if cur is moved:
                moved.append("#" + line)  # demote under the Appendix heading
                continue
        elif line.startswith("### ") and cur is moved:
            moved.append("#" + line)
            continue
        (cur if cur is not None else main).append(line)
    if moved:
        main += ["", "## Appendix: working notes", ""] + moved
    return main


EVIDENCE_ID = re.compile(r"\b(?:INT|TKT|MET|SRV|CMP|DOC|EXP|USR|COD|SCR|BAS)-\d+")


def sources_table(md, register_path):
    cited = set(EVIDENCE_ID.findall(md))
    rows = []
    with open(register_path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("|"):
                continue
            c = split_row(line)
            if c and c[0] in cited and len(c) >= 6:
                rows.append(f"| {c[0]} | {c[2]} | {c[3]} | {c[4]} | {c[5]} |")
    if not rows:
        return ""
    return ("\n\n## Sources\nEvidence cited in this document, from the evidence register. "
            "Raw evidence is not included.\n\n| ID | What it is | Date | Who / segment | Reliability |\n"
            "|---|---|---|---|---|\n" + "\n".join(rows) + "\n")


def convert(md, title=None, reader=False, html=False):
    lines = md.splitlines()
    meta, lines = front_matter(lines)
    if reader:
        lines = to_appendix(lines)
    d = HtmlDoc() if html else Doc()
    if meta:
        bits = [f"{k}: {meta[k]}" for k in ("initiative", "stage", "version", "status", "updated") if k in meta]
        if bits:
            d.para(" · ".join(bits), style="Meta")
    i = 0
    in_comment = False
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if in_comment:
            in_comment = "-->" not in s
            i += 1
            continue
        if s.startswith("<!--"):
            in_comment = "-->" not in s
            i += 1
            continue
        if not s or re.fullmatch(r"-{3,}|\*{3,}|_{3,}", s):
            i += 1
            continue
        if s.startswith("```"):
            block = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(lines[i])
                i += 1
            d.code(block)
            i += 1
            continue
        m = re.match(r"(#{1,6})\s+(.*)", s)
        if m:
            level = len(m.group(1))
            style = "Title" if level == 1 else f"Heading{min(level - 1, 3)}"
            d.para(m.group(2), style=style, keep_next=True)
            i += 1
            continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{2,}", lines[i + 1]):
            rows = [split_row(s)]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            d.table(rows)
            continue
        if s.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip()[1:].strip())
                i += 1
            d.para(" ".join(q for q in quote if q), style="Quote", italic=True)
            continue
        m = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)", line)
        if m:
            depth = len(m.group(1).replace("\t", "  ")) // 2
            marker = m.group(2)
            prefix = "•\t" if marker in "-*+" else f"{marker}\t"
            text = m.group(3)
            i += 1
            while i < len(lines) and lines[i].startswith("  ") and lines[i].strip() \
                    and not re.match(r"^\s*([-*+]|\d+[.)])\s+", lines[i]):
                text += " " + lines[i].strip()
                i += 1
            d.para(text, style="ListPara", indent=360 + 360 * depth, prefix=prefix)
            continue
        para = [s]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(
                r"^\s*(#{1,6}\s|[-*+]\s|\d+[.)]\s|\||>|```)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        d.para(" ".join(para))
    return d, (title or meta.get("initiative") or "Document")


STYLES = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="{W_NS}">
<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri" w:eastAsia="Calibri"/><w:sz w:val="22"/><w:lang w:val="en-US"/></w:rPr></w:rPrDefault>
<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="276" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>
<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="200"/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:color w:val="0F172A"/><w:sz w:val="40"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:before="320" w:after="120"/><w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:b/><w:color w:val="1F4E79"/><w:sz w:val="30"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:before="240" w:after="80"/><w:outlineLvl w:val="2"/></w:pPr><w:rPr><w:b/><w:color w:val="1F4E79"/><w:sz w:val="25"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:before="200" w:after="60"/><w:outlineLvl w:val="3"/></w:pPr><w:rPr><w:b/><w:sz w:val="23"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Meta"><w:name w:val="Meta"/><w:basedOn w:val="Normal"/><w:rPr><w:color w:val="64748B"/><w:sz w:val="18"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Quote"><w:name w:val="Quote"/><w:basedOn w:val="Normal"/><w:pPr><w:ind w:left="567"/></w:pPr><w:rPr><w:color w:val="334155"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="ListPara"><w:name w:val="List Paragraph"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="60"/></w:pPr></w:style>
<w:style w:type="paragraph" w:styleId="Code"><w:name w:val="Code"/><w:basedOn w:val="Normal"/><w:pPr><w:shd w:val="clear" w:color="auto" w:fill="F1F5F9"/><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr><w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/><w:sz w:val="19"/></w:rPr></w:style>
<w:style w:type="table" w:styleId="HarnessTable"><w:name w:val="Harness Table"/><w:tblPr><w:tblBorders>
<w:top w:val="single" w:sz="4" w:color="CBD5E1"/><w:left w:val="single" w:sz="4" w:color="CBD5E1"/><w:bottom w:val="single" w:sz="4" w:color="CBD5E1"/><w:right w:val="single" w:sz="4" w:color="CBD5E1"/><w:insideH w:val="single" w:sz="4" w:color="CBD5E1"/><w:insideV w:val="single" w:sz="4" w:color="CBD5E1"/>
</w:tblBorders><w:tblCellMar><w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar></w:tblPr><w:rPr><w:sz w:val="19"/></w:rPr></w:style>
</w:styles>"""


def write_docx(doc, title, path):
    body = "".join(doc.body)
    document = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                f'<w:document xmlns:w="{W_NS}" xmlns:r="{R_NS}"><w:body>{body}'
                '<w:sectPr><w:pgSz w:w="12240" w:h="15840"/>'
                '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="567" w:footer="567" w:gutter="0"/>'
                '</w:sectPr></w:body></w:document>')
    rels = ['<Relationship Id="rIdS" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>']
    rels += [f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" '
             f'Target="{x(url)}" TargetMode="External"/>' for rid, url in doc.links]
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    files = {
        "[Content_Types].xml": '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
        '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
        '</Types>',
        "_rels/.rels": '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
        '</Relationships>',
        "word/_rels/document.xml.rels": '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{"".join(rels)}</Relationships>',
        "word/document.xml": document,
        "word/styles.xml": STYLES,
        "docProps/core.xml": '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        f'<dc:title>{x(title)}</dc:title><dc:creator>Product Harness</dc:creator>'
        f'<dcterms:created xsi:type="dcterms:W3CDTF">{now}</dcterms:created></cp:coreProperties>',
    }
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, content in files.items():
            z.writestr(name, content)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--title")
    ap.add_argument("--reader", action="store_true", help="move working sections to an appendix")
    ap.add_argument("--sources", metavar="EVIDENCE_INDEX", help="append a Sources table from this register")
    ap.add_argument("--html", action="store_true", help="write HTML (for Google Docs) instead of .docx")
    a = ap.parse_args()
    with open(a.input, encoding="utf-8") as f:
        md = f.read()
    if a.sources:
        md += sources_table(md, a.sources)
    doc, title = convert(md, a.title, a.reader, a.html)
    if a.html:
        with open(a.output, "w", encoding="utf-8") as f:
            f.write(doc.html(title))
    else:
        write_docx(doc, title, a.output)
    print(f"wrote {a.output}")


if __name__ == "__main__":
    sys.exit(main())
