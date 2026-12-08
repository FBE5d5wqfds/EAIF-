# Builds docs/Group_8_Methods_Explained.pdf (BFH layout) from docs/Group_8_Methods_Explained.md, the single source of the text.
# Usage: python build_methods.py OUT_DIR   (needs reportlab; same converter as build_qa.py)
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import renderbfh as R
from md2bfh import md_to_blocks, page_count

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
title, intro_text, blocks = md_to_blocks(os.path.join(HERE, "..", "docs", "Group_8_Methods_Explained.md"))
meta = [["Institution", "Bern University of Applied Sciences (BFH)"], ["Course", "EAIF: AI for Finance, Autumn Semester 2026"],
        ["Group", "Group_8 (Beyeler Fabian, Lussi Laurin, Griessen Jan)"],
        ["Document type", "Plain-language explainer of tasks (b), (c) and (d): model choice, regression and tests, backtest"],
        ["Source of numbers", "Submitted notebook (Group_8_notebook.ipynb) and memo; numbers marked [post-check] were computed after "
                              "hand-in with the notebook's code and are not in the submission"]]
out = os.path.join(OUT, "Group_8_Methods_Explained.pdf")
R.build_pdf(out, blocks, "Methods explained", "Model choice, regression and tests, backtest",
            "EAIF Group Assignment AS 2026 | Methods explained", "Group_8 | Status 8 December 2026", meta=meta, purpose=intro_text)
print("built", out, "pages:", page_count(out))
