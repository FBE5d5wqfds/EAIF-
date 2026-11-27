# Fillable coaching checklist (BFH layout): per question a box "asked", answer options to tick (our preference marked) and a notes field.
# Usage: python build_checklist.py OUT_DIR
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import renderbfh as R
from reportlab.platypus import Flowable, Paragraph
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle

PREF = "our preference"
SECTIONS = [
    ("Memo", [
        ("Does a separate cover page count towards the 3 pages, or should the title block sit at the top of page 1?",
         [("Cover counts: title block on page 1", True), ("Separate cover is fine, not counted", False)]),
        ("Are 10 pt text and 8 pt tables acceptable, with the audit, model and region tables in the body and the figures in the appendix?",
         [("Fine as is", True), ("Some figures needed in the body", False), ("Larger fonts needed", False)]),
        ("The handout names four roles; we are three. May one person hold two roles, and how detailed should the roles section be?",
         [("One person may hold two roles", True), ("All four roles must be named", False), ("A short role line is enough", False)]),
        ("Is 'What would change with real data' the right length (about 0.6 page)? Is one external reference (Berg, Koelbel and Rigobon, 2022) welcome?",
         [("Length fine", True), ("Should be longer", False), ("External reference welcome", True)]),
        ("Should the memo say how AI tools were used, and if so, where and how briefly?",
         [("One sentence in the memo", True), ("In the appendix", False), ("Not needed", False)]),
    ]),
    ("Analysis choices", [
        ("Eight monthly returns are exactly -95% (nothing below): keep and document them, or treat them as missing?",
         [("Keep and document", True), ("Set to missing and rerun", False)]),
        ("Unit error: we flag 28 firms by comparing carbon, water and energy with sales. Is that the expected list, or should a size cut-off be used?",
         [("28 firms is fine", True), ("Use a size cut-off", False)]),
        ("Europe from 2021: we report the Holm-adjusted p (0.018) and the p with years as the unit (about 0.09). Is that the honesty you expect?",
         [("Report both", True), ("Holm only", False), ("Years as the unit only", False)]),
        ("Backtest: formation year 2025 is left out (only 6 months); gradient boosting is tuned once on the training years. Acceptable as stated?",
         [("Both fine as stated", True), ("Include 2025", False), ("Re-tune each year", False)]),
        ("We added extra checks (time-ordered validation, random portfolios, the floor without the model). Helpful, or stay closer to the deliverables?",
         [("Helpful, keep in the appendix", True), ("Cut them", False)]),
    ]),
    ("Slides and presentation", [
        ("Is the talk 8 or 10 minutes, and how long are the questions? Do all three of us have to speak?",
         [("8 minutes", True), ("10 minutes", False), ("All three must speak", False)]),
        ("Do the title and closing slides count towards the maximum of 8 slides?",
         [("They do not count", False), ("They count (we are at the limit)", False)]),
        ("Is our audit slide (table plus pipeline) what you had in mind, or too dense?",
         [("Fine as is", True), ("Too dense: cut", False)]),
        ("Overall density: 8 slides with many numbers for 8 minutes. Cut detail, or keep it for readers of the PDF?",
         [("Keep the detail", True), ("Cut the third card on slides 4 to 6", False)]),
        ("Slide 7 cites the starter notebook ('one genuine relationship was planted'). Acceptable source, or should the argument stand without it?",
         [("Acceptable source", True), ("Argue without it", False)]),
        ("Slide 7 keeps the handout's title 'What would change with real data'. Preferred, or a message title?",
         [("Keep the handout title", True), ("Use a message title", False)]),
        ("Was our slide PDF received, and can we still update it after today?",
         [("Received", False), ("Updates allowed until 7 December", False)]),
        ("Can we present from our own laptop, or should we send the PDF beforehand?",
         [("Own laptop", False), ("Send the PDF beforehand", False)]),
    ]),
    ("Submission", [
        ("Exact deadline and format for the notebook: executed with outputs, file name?",
         [("Executed with outputs", True), ("File name Group_8_notebook.ipynb is fine", True)]),
        ("Is the one-sentence answer in results.json fine (it uses 'premium' with the caution in the same sentence)?",
         [("Fine as is", True), ("Change the wording", False)]),
        ("Where and by when do we fill in the peer evaluation?", []),
    ]),
    ("General feedback", [
        ("What would you cut or strengthen in the memo?", []),
        ("Which slide would you change first?", []),
        ("Is anything in our conclusion too strong or too weak?", []),
    ]),
]

QSTYLE = ParagraphStyle("q", parent=R.S["body"], fontName="Carlito-Bold", fontSize=10, leading=13, spaceAfter=0)
OSTYLE = ParagraphStyle("o", parent=R.S["body"], fontSize=9.6, leading=12, spaceAfter=0)
PSTYLE = ParagraphStyle("p", parent=OSTYLE, fontName="Carlito-Italic", textColor=R.SLATE)
BOX, LEFT, OPT_H, NOTES_H, PAD = 11, 44, 15, 30, 7

class Question(Flowable):
    def __init__(self, num, text, options):
        super().__init__(); self.num, self.text, self.options = num, text, options
        self.q = Paragraph(text, QSTYLE)
    def wrap(self, aw, ah):
        self.w = aw; _, self.qh = self.q.wrap(aw - LEFT - 10, ah)
        self.h = PAD + self.qh + 4 + len(self.options) * OPT_H + 4 + NOTES_H + PAD
        return aw, self.h
    def draw(self):
        c = self.canv; f = c.acroForm; y = self.h - PAD
        c.setFillColor(R.ZEBRA if self.num % 2 else colors.white); c.setStrokeColor(R.LINE); c.setLineWidth(0.5)
        c.rect(0, 0, self.w, self.h, fill=1, stroke=1)
        c.setFont("Carlito-Bold", 10); c.setFillColor(R.SLATE_DARK); c.drawString(6, y - 10, f"Q{self.num}")
        f.checkbox(name=f"asked_{self.num}", tooltip=f"Q{self.num} asked", x=24, y=y - BOX - 1, size=BOX, relative=True, fieldFlags="",
                   borderColor=R.SLATE, fillColor=colors.white, textColor=R.INK, buttonStyle="check")
        self.q.drawOn(c, LEFT, y - self.qh); y -= self.qh + 4
        for k, (label, pref) in enumerate(self.options):
            f.checkbox(name=f"q{self.num}_opt{k + 1}", tooltip=label, x=LEFT, y=y - BOX - 1, size=BOX, relative=True, fieldFlags="",
                       borderColor=R.SLATE, fillColor=colors.white, textColor=R.INK, buttonStyle="check")
            p = Paragraph(label + (f'  <font name="Carlito-Italic" color="#697d91">({PREF})</font>' if pref else ""), OSTYLE)
            p.wrap(self.w - LEFT - 20, OPT_H); p.drawOn(c, LEFT + BOX + 6, y - 12); y -= OPT_H
        y -= 4
        c.setFont("Carlito", 8.6); c.setFillColor(R.MUTED); c.drawString(LEFT, y - 9, "Answer / notes")
        f.textfield(name=f"notes_{self.num}", tooltip=f"Q{self.num} notes", x=LEFT + 62, y=y - NOTES_H, width=self.w - LEFT - 62 - 8, height=NOTES_H,
                    relative=True, fieldFlags="multiline", maxlen=2000, fontName="Helvetica", fontSize=9, borderColor=R.LINE,
                    fillColor=colors.white, textColor=R.INK, borderWidth=0.6)

blocks, n = [], 0
blocks.append(("callout", "**How to use.** Tick **Q** when a question is asked, tick the answer the lecturer gives and type or write details in the notes field. "
               "Options marked *our preference* are what we currently do or plan; if the lecturer agrees, nothing changes. The boxes and fields work in Acrobat, Preview and most browsers, and print as empty boxes."))
for title, qs in SECTIONS:
    blocks.append(("h1", title))
    for text, opts in qs:
        n += 1; blocks += [("draw", Question(n, text, opts))]
blocks.append(("h1", "After the coaching"))
blocks.append(("bul", ["Send the answers to the group the same day, and decide who changes what (memo, slides, notebook).",
                        "If anything in the notebook changes (for example the -95% returns), Fabian reruns it once, and the memo, slides and results.json are checked against the new numbers."]))

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
out = os.path.join(OUT, "Coaching_Checklist_Group_8.pdf")
meta = [["Group", "Group_8 (Beyeler Fabian, Lussi Laurin, Griessen Jan)"], ["Coaching", "Thursday 19 November 2026: review of the memo and the slides"],
        ["Bring", "Memo (3-page version), Group_8_slides.pdf, notebook link, Presentation_Guide_Group_8.pdf"]]
R.build_pdf(out, blocks, "Coaching checklist", "Questions for the lecturer, with boxes to tick and space for the answers",
            "EAIF Group Assignment AS 2026 | Coaching checklist", "Group_8 | Coaching 19 November 2026", meta=meta,
            purpose="Ask every question, tick the answer and note what the lecturer says, so the group can act on it the same day.")
print("built", out, "questions:", n)
