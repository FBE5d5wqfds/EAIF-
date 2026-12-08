# Shared converter: a Markdown file (the single source of a document's text) -> blocks for renderbfh.build_pdf (BFH layout).
# Supports: '# ' title (lines up to the first '---' become the purpose box), '## ' and '### ' headings, tables, '- ' and '1. ' lists,
# '> ' callout boxes, paragraphs, and bold question lines ("**1.2 ...**") that become headings kept with their answer.
import os, re
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Spacer, CondPageBreak
from reportlab.lib.styles import ParagraphStyle
import renderbfh as R

# Symbols the Carlito subset lacks: draw them in a fallback font, or replace them with ASCII if none is installed
MISSING = "²×áöβ→√≈✎Σ−±"
ASCII = {"²": "^2", "×": "x", "á": "a", "ö": "o", "β": "beta", "→": "->", "√": "sqrt", "≈": "~", "✎": "[own words]",
         "Σ": "sum", "−": "-", "±": "+/-"}
SYM = None
for p in ["/System/Library/Fonts/Supplemental/Arial Unicode.ttf", "/Library/Fonts/Arial Unicode.ttf"]:
    if os.path.exists(p):
        pdfmetrics.registerFont(TTFont("Sym", p)); SYM = "Sym"; break

_inl = R.inl
def inl(t):
    t = t.replace("`", "")                                   # inline code: plain text in the PDF
    t = _inl(t)
    for ch in MISSING:
        t = t.replace(ch, f'<font name="{SYM}">{ch}</font>' if SYM else ASCII[ch])
    return t
R.inl = inl                                                  # tables and callouts use the same inline markup

QSTYLE = R.st("q", fontName="Carlito-Bold", fontSize=10.4, leading=13.6, textColor=R.SLATE_DARK, spaceBefore=7, spaceAfter=2, keepWithNext=1)
H2 = ParagraphStyle("h2k", parent=R.S["h2"], keepWithNext=1)
QUESTION = re.compile(r"^\*\*((?:\d+\.\d+ |E\.\d+\.\d+ |Slide).+?)\*\*\s*(.*)$")

def table_block(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
    rows = [r for r in rows if not all(re.fullmatch(r":?-{3,}:?", c) for c in r)]
    width = [max(len(r[i]) for r in rows) ** 0.8 for i in range(len(rows[0]))]   # wider text, wider column, damped
    return ("tbl", rows, [w / sum(width) for w in width], 8.4)

def md_to_blocks(src):
    """Returns (title, intro_text, blocks)."""
    lines = open(src, encoding="utf-8").read().split("\n")
    title, intro, blocks, buf, i = None, [], [], [], 0

    def flush():
        if buf:
            text = " ".join(s.strip() for s in buf); buf.clear()
            m = QUESTION.match(text)
            if m:
                blocks.append(("draw", Paragraph(inl(m.group(1)), QSTYLE)))
                if m.group(2): blocks.append(("p", m.group(2)))
            else:
                blocks.append(("p", text))

    while i < len(lines):
        l = lines[i]
        if l.startswith("# "):
            title = l[2:].strip(); i += 1
            while i < len(lines) and not lines[i].startswith("---"):
                intro.append(lines[i].strip()); i += 1
            continue
        if l.strip() == "---" or not l.strip():
            flush(); i += 1; continue
        if l.startswith("## "):
            flush(); blocks.append(("h1", l[3:].strip())); i += 1; continue
        if l.startswith("### "):
            flush(); blocks += [("draw", CondPageBreak(50)), ("draw", Paragraph(inl(l[4:].strip()), H2))]; i += 1; continue   # h2 never alone at a page end
        if l.startswith(">"):
            flush(); cl = []
            while i < len(lines) and lines[i].startswith(">"):
                cl.append(lines[i][1:].strip()); i += 1
            blocks.append(("callout", " ".join(cl))); continue
        if l.startswith("|"):
            flush(); tl = []
            while i < len(lines) and lines[i].startswith("|"):
                tl.append(lines[i]); i += 1
            blocks.append(table_block(tl)); continue
        m = re.match(r"^(- |\d+\. )(.*)", l)
        if m:
            flush(); item = [m.group(2)]; i += 1
            while i < len(lines) and lines[i].startswith("  ") and lines[i].strip():   # continuation lines of the item
                item.append(lines[i].strip()); i += 1
            bullet = "•" if m.group(1) == "- " else m.group(1).strip()
            blocks.append(("draw", Paragraph(inl(" ".join(item)), R.S["bullet"], bulletText=bullet)))
            if i >= len(lines) or not re.match(r"^(- |\d+\. )", lines[i]):
                blocks.append(("draw", Spacer(1, 2)))
            continue
        buf.append(l); i += 1
    flush()
    return title, " ".join(s for s in intro if s), blocks

def page_count(path):
    try:
        import fitz; return len(fitz.open(path))
    except ImportError:
        return "?"
