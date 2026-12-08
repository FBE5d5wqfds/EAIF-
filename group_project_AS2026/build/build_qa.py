# Builds docs/Group_8_QA_answers.pdf (BFH layout) from docs/Group_8_QA_answers.md, the single source of the text.
# Usage: python build_qa.py OUT_DIR   (needs reportlab; uses Arial Unicode for symbols missing from Carlito, ASCII fallback otherwise)
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import renderbfh as R
from md2bfh import md_to_blocks, page_count

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
title, intro_text, blocks = md_to_blocks(os.path.join(HERE, "..", "docs", "Group_8_QA_answers.md"))
meta = [["Institution", "Bern University of Applied Sciences (BFH)"], ["Course", "EAIF: AI for Finance, Autumn Semester 2026"],
        ["Group", "Group_8 (Beyeler Fabian, Lussi Laurin, Griessen Jan)"],
        ["Document type", "Answers with explanations to the likely lecturer questions (versions 1 and 2 of the question list)"],
        ["Key dates", "Slides due Mon 7 Dec 2026, 23:59; presentation Tue 8 Dec 2026 (8 minutes plus questions)"],
        ["Source of numbers", "Submitted notebook (Group_8_notebook.ipynb); numbers marked [post-check] were computed on 3 and 8 Dec 2026 from the "
                              "notebook's code and data and are not in the submission"]]
out = os.path.join(OUT, "Group_8_QA_answers.pdf")
sub = title.split(": ", 1)[-1]
R.build_pdf(out, blocks, "Q&A answers", sub[0].upper() + sub[1:],
            "EAIF Group Assignment AS 2026 | Q&A answers", "Group_8 | Status 8 December 2026", meta=meta, purpose=intro_text)
print("built", out, "pages:", page_count(out))
