# Builds docs/Group_8_QA_answers.pdf (BFH layout) from docs/Group_8_QA_answers.md, the single source of the text.
# Usage: python build_qa.py OUT_DIR   (needs reportlab; uses Arial Unicode for symbols missing from Carlito, ASCII fallback otherwise)
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Spacer
import renderbfh as R

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SRC = os.path.join(HERE, "..", "docs", "Group_8_QA_answers.md")

# Symbols the Carlito subset lacks: draw them in a fallback font, or replace them with ASCII if none is installed
MISSING = "²×áöβ→√≈✎"
ASCII = {"²": "^2", "×": "x", "á": "a", "ö": "o", "β": "beta", "→": "->", "√": "sqrt", "≈": "~", "✎": "[own words]"}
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

def para(text, style="body", bullet=None):
    return ("draw", Paragraph(inl(text), R.S[style], bulletText=bullet)) if bullet else ("p", text)

def table_block(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
    rows = [r for r in rows if not all(re.fullmatch(r":?-{3,}:?", c) for c in r)]
    width = [max(len(r[i]) for r in rows) ** 0.8 for i in range(len(rows[0]))]   # wider text, wider column, damped
    return ("tbl", rows, [w / sum(width) for w in width], 8.4)

lines = open(SRC, encoding="utf-8").read().split("\n")
title, intro, blocks, i = None, [], [], 0
buf = []                                                     # current paragraph lines
QSTYLE = R.st("q", fontName="Carlito-Bold", fontSize=10.4, leading=13.6, textColor=R.SLATE_DARK, spaceBefore=7, spaceAfter=2, keepWithNext=1)
def flush():
    # a paragraph that opens with a bold question ("**1.2 ...**" or a bold-only line) gets the question as its own heading,
    # kept on the same page as the start of its answer
    global buf
    if buf:
        text = " ".join(s.strip() for s in buf); buf = []
        m = re.match(r"^\*\*((?:\d+\.\d+ |Slide).+?)\*\*\s*(.*)$", text)
        if m:
            blocks.append(("draw", Paragraph(inl(m.group(1)), QSTYLE)))
            if m.group(2): blocks.append(("p", m.group(2)))
        else:
            blocks.append(("p", text))

while i < len(lines):
    l = lines[i]
    if l.startswith("# "):
        title = l[2:].strip(); i += 1
        while i < len(lines) and not lines[i].startswith("---"):   # the lines up to the first rule become the purpose box
            intro.append(lines[i].strip()); i += 1
        continue
    if l.strip() == "---" or not l.strip():
        flush(); i += 1; continue
    if l.startswith("## "):
        flush(); blocks += [("h1", l[3:].strip())]; i += 1; continue
    if l.startswith("### "):
        flush(); blocks += [("h2", l[4:].strip())]; i += 1; continue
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

intro_text = " ".join(s for s in intro if s)
meta = [["Institution", "Bern University of Applied Sciences (BFH)"], ["Course", "EAIF: AI for Finance, Autumn Semester 2026"],
        ["Group", "Group_8 (Beyeler Fabian, Lussi Laurin, Griessen Jan)"],
        ["Document type", "Answers with explanations to the likely lecturer questions (versions 1 and 2 of the question list)"],
        ["Key dates", "Slides due Mon 7 Dec 2026, 23:59; presentation Tue 8 Dec 2026 (8 minutes plus questions)"],
        ["Source of numbers", "Submitted notebook (Group_8_notebook.ipynb); numbers marked [post-check] were computed on 3 Dec 2026 with the "
                              "notebook's own code and are not in the submission"]]
out = os.path.join(OUT, "Group_8_QA_answers.pdf")
R.build_pdf(out, blocks, "Q&A answers", title.split(": ", 1)[-1][0].upper() + title.split(": ", 1)[-1][1:],
            "EAIF Group Assignment AS 2026 | Q&A answers", "Group_8 | Status 3 December 2026", meta=meta, purpose=intro_text)
try:
    import fitz; print("built", out, "pages:", len(fitz.open(out)))
except ImportError:
    print("built", out)
