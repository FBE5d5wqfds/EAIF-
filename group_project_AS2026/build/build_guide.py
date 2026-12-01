# Builds docs/Presentation_Guide_Group_8.pdf (BFH layout) with a picture of every slide.
# Usage: python build_guide.py OUT_DIR   (reads ../presentation/Group_8_slides.pdf; needs pymupdf)
import sys, os, re, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fitz

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
thumbs = tempfile.mkdtemp(prefix="g8_slides_")
deck = fitz.open(os.path.join(HERE, "..", "presentation", "Group_8_slides.pdf"))
for i, page in enumerate(deck, 1):
    page.draw_rect(page.rect, color=(0.79, 0.82, 0.84), width=2.5)   # thin frame so white slides stand out on the page
    page.get_pixmap(dpi=110, alpha=False).save(os.path.join(thumbs, f"slide_{i}.png"))
os.environ["G8_THUMBS"] = thumbs

import renderbfh as R
import guide_content as G

meta = [["Institution", "Bern University of Applied Sciences (BFH)"], ["Course", "EAIF: AI for Finance, Autumn Semester 2026"],
        ["Group", "Group_8 (Beyeler Fabian, Lussi Laurin, Griessen Jan)"],
        ["Document type", "Guide for all three members: decisions, slide-by-slide explanation, script for three speakers, questions to expect"],
        ["Key dates", "Slides due Mon 7 Dec 2026, 23:59; presentation Tue 8 Dec 2026 (8 minutes plus questions). Memo, notebook and results.json handed in on 27 Nov 2026"],
        ["Source of numbers", "Submitted notebook (Group_8_notebook.ipynb, confirmed by a fresh Colab run) and the final slide deck (Group_8_slides.pdf)"]]
out = os.path.join(OUT, "Presentation_Guide_Group_8.pdf")
R.build_pdf(out, G.BLOCKS, G.TITLE, G.SUB, "EAIF Group Assignment AS 2026 | Presentation guide", "Group_8 | Status 1 December 2026",
            meta=meta, purpose="Everything the three of us need to give and defend the talk: why we decided what we did, what every slide shows, "
                               "who says what, and how to answer the questions.")

# script length check: Part 3 paragraphs only, stage directions removed
part3 = G.BLOCKS[[i for i, b in enumerate(G.BLOCKS) if b[0] == "h1" and b[1].startswith("Part 3")][0]:
                 [i for i, b in enumerate(G.BLOCKS) if b[0] == "h2" and b[1] == "Rehearsal plan"][0]]
words, speaker = {}, None
for b in part3:
    if b[0] == "h2": speaker = b[1].split(":")[0]
    if b[0] == "p":
        n = len(re.sub(r"\*\[[^\]]*\]\*", "", b[1]).split()); words[speaker] = words.get(speaker, 0) + n
print("built", out, "pages:", len(fitz.open(out)), "script words:", words, "total", sum(words.values()))
