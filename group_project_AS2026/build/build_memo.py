"""Decision memo for the investment committee (Group_8): cover page, 3-page body, appendix.
Written after the coaching of 19 Nov 2026: real-world tone, recommendation first, economic essence in simple words,
analysis details in the appendix, methods beyond the course explained in A6. Numbers: submission notebook.
Usage: python build_memo.py OUT.docx"""
import sys, os, re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "..", "results_sheets", "figures", "")
LOGO = os.path.join(HERE, "assets", "bfh_logo.png")
OUT = sys.argv[1]
import json
PAGES = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
INK = RGBColor(0x1F, 0x2A, 0x33); MUTED = RGBColor(0x69, 0x7D, 0x91); SLATE = "697D91"; ZEBRA = "EEF2F4"; LINE = "C9D1D6"; YELLOW = "FFF3CC"

doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, side, Cm(2))
sec.header_distance = Cm(1); sec.footer_distance = Cm(1)
st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.paragraph_format.space_after = Pt(3); st.paragraph_format.space_before = Pt(0); st.paragraph_format.line_spacing = 1.0

SLATE_DARK = RGBColor(0x4A, 0x5A, 0x6A)
def rule_below(p, color="FAC300", size=8):
    pPr = p._p.get_or_add_pPr(); b = OxmlElement("w:pBdr"); e = OxmlElement("w:bottom")
    e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(size)); e.set(qn("w:space"), "1"); e.set(qn("w:color"), color); b.append(e); pPr.append(b)
# no header or footer on the cover; body pages: header text with a thin yellow rule
sec.different_first_page_header_footer = True
hp = sec.header.paragraphs[0]; hr = hp.add_run("EAIF Group Assignment AS 2026 | Decision memo to the investment committee | Group_8")
hr.font.size = Pt(8); hr.font.color.rgb = MUTED; rule_below(hp)
# footer with page number
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = fp.add_run("Group_8 | page "); r.font.size = Pt(8)
for code in ("begin", None, "end"):
    run = fp.add_run(); run.font.size = Pt(8)
    if code is None:
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = "PAGE"; run._r.append(it)
    else:
        fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), code); run._r.append(fc)

def runs(p, text, size=None, color=None):
    for part in re.split(r"(\*\*.+?\*\*|\*[^*]+?\*)", text):
        if not part:
            continue
        if part.startswith("**"):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("*"):
            r = p.add_run(part[1:-1]); r.italic = True
        else:
            r = p.add_run(part)
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color
    return p

def para(text, size=None, after=3, before=0, align=None, color=None):
    p = doc.add_paragraph(); runs(p, text, size, color)
    p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(before)
    if align: p.alignment = align
    return p

def head(text, size=11, before=6):
    p = doc.add_paragraph(); r = p.add_run(text); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = SLATE_DARK if size >= 11 else INK
    p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(2); p.paragraph_format.keep_with_next = True
    return p

def bullet(text, size=10):
    p = doc.add_paragraph(style="List Bullet"); runs(p, text, size)
    p.paragraph_format.space_after = Pt(1); p.paragraph_format.left_indent = Cm(0.5)
    return p

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), hexcol); tcPr.append(s)

def borders(table, color=LINE):
    tblPr = table._tbl.tblPr; b = OxmlElement("w:tblBorders")
    for edge in ("top", "bottom", "insideH"):
        e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:color"), color); b.append(e)
    for edge in ("left", "right", "insideV"):
        e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), "nil"); b.append(e)
    tblPr.append(b)

def cell_margins(table, top=20, bottom=20, left=60, right=60):
    tblPr = table._tbl.tblPr; m = OxmlElement("w:tblCellMar")
    for k, v in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        e = OxmlElement(f"w:{k}"); e.set(qn("w:w"), str(v)); e.set(qn("w:type"), "dxa"); m.append(e)
    tblPr.append(m)

def table(rows, widths_cm, size=8, num_cols=(), bold_rows=(), caption=None, note=None, highlight=()):
    if caption:
        p = para(caption, size=8.5, after=1, before=3); p.paragraph_format.keep_with_next = True
        for r in p.runs: r.bold = True
    t = doc.add_table(rows=len(rows), cols=len(rows[0])); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False; borders(t); cell_margins(t)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j); c.width = Cm(widths_cm[j])
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            runs(p, val, size, RGBColor(0xFF, 0xFF, 0xFF) if i == 0 else None)
            if i == 0:
                shade(c, SLATE)
                for r in p.runs: r.bold = True
            elif i in highlight:
                shade(c, YELLOW)
            elif i % 2 == 0:
                shade(c, ZEBRA)
            if i in bold_rows:
                for r in p.runs: r.bold = True
            if j in num_cols:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    trPr = t.rows[0]._tr.get_or_add_trPr(); h = OxmlElement("w:tblHeader"); h.set(qn("w:val"), "true"); trPr.append(h)
    if note:
        para(note, size=7.5, after=4, before=1)
    return t

def boxed(text, fill="1F2A33", color=RGBColor(0xFF, 0xFF, 0xFF), size=10.5):
    t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    c = t.cell(0, 0); c.width = Cm(17); shade(c, fill); cell_margins(t, 90, 90, 140, 140)
    p = c.paragraphs[0]; runs(p, text, size, color); p.paragraph_format.space_after = Pt(0)
    para("", after=2)

def figure(name, width_cm, caption):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(1)
    p.add_run().add_picture(FIG + name, width=Cm(width_cm)); p.paragraph_format.keep_with_next = True
    para(caption, size=8, after=6)

def page_break():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

# ============================================================ COVER PAGE (not counted): the group's own design, full page, own section
from docx.enum.section import WD_SECTION
for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, side, Cm(0))
sec.header_distance = Cm(0); sec.footer_distance = Cm(0)
p = doc.paragraphs[0] if doc.paragraphs else doc.add_paragraph()
p.paragraph_format.space_after = Pt(0); p.paragraph_format.space_before = Pt(0)
p.add_run().add_picture(os.path.join(HERE, "assets", "memo_cover.png"), width=Cm(21.0), height=Cm(29.6))
body = doc.add_section(WD_SECTION.NEW_PAGE)
body.page_height, body.page_width = Cm(29.7), Cm(21.0)
for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(body, side, Cm(2))
body.header_distance = Cm(1); body.footer_distance = Cm(1); body.different_first_page_header_footer = False

# ============================================================ PAGE 1
boxed("**Recommendation: do not allocate capital to an ESG-score or model-based stock selection rule.** "
      "Neither the scores nor the models gave a reliable edge after costs. The one positive signal, European companies since 2021, "
      "is too narrow and too recent to invest on; we would revisit it if it holds on new data.")

head("1  The question", before=2)
para("Can we earn a higher return by buying companies with good ESG scores, or by letting a model pick stocks from company and ESG data, "
     "and can we trust the data enough to decide? The economic idea is simple: if good environmental behaviour is not yet reflected in "
     "share prices, high-score companies should earn more than comparable companies; if prices already reflect it, there is nothing extra to earn. "
     "**Our answer:** the data needed careful cleaning, no model forecast returns better than a simple average, a good Environmental score went with "
     "higher returns only among European companies since 2021, and a trading rule with an ESG filter showed no advantage that can be told apart from luck.")

head("2  The data")
para("1,376 listed companies over fiscal years 2012 to 2025 (389 of them disappear along the way): yearly accounts, ESG scores and "
     "environmental figures, a later revised version of the scores, monthly share returns, market data, and a list of today's companies. "
     "We act as an investor who decides once a year on **1 July**, using only what was published by then, and holds the chosen shares for "
     "twelve months. The data are simulated by the course, so they test our method rather than the real market; we treat them as if they were real. "
     "Source: \"Simulated ESG and stock-return dataset, EAIF course, Autumn Semester 2026, CC BY 4.0\", https://github.com/umatter/EDFB/tree/main/data/esg2026.")

head("3  Can we trust the data? The audit and our method")
para("Before using any number we checked all five files. Seven problems would each have distorted the decision; one of them would have "
     "produced a forecasting edge that does not exist (Table 1; detail in A1). Each effect is measured one problem at a time.", after=1)
table([
    ["Issue", "How detected", "Treatment", "Effect on one headline number"],
    ["28 companies report revenue and market value about 1,000 times too large", "Their carbon, water and energy figures fit their true size", "Divide by 1,000", "Mean market value 213,205 to 14,108 USD million"],
    ["300 monthly returns appear twice", "Duplicate company-month entries", "Keep one", "Company-years with a full year: 9,002 to 9,182"],
    ["One column (Analyst_Outlook) behaves as if it contains next year's return", "It matches next year's return far too well (0.68), earlier years not at all", "Never used", "A model using it: error 29.1 instead of 37.6 (naive 37.2)"],
    ["The list of today's companies holds only survivors (987 of 1,376)", "File sizes; 389 companies leave before 2025", "Use all companies", "Benchmark return 4.62% a year, 5.18% on survivors only"],
    ["The revised ESG scores behave as if they were revised with hindsight", "What the revision added matches later returns", "Use the scores as originally published", "Link to next year's return 0.010 vs 0.056"],
    ["Environmental figures missing for 13.2% of rows, more often for low scorers", "Average score 47.2 where missing vs 56.5", "Keep the rows, mark them", "Model error 38.10 vs 38.05 without these figures"],
    ["Scores at exactly 0 or 100 (213 rows); 8 returns of exactly -95%", "Counts at the limits", "Keep and document", "Model error 38.10 vs 38.00 without them"],
], [4.6, 4.2, 2.6, 5.6], caption="Table 1. What we found in the data and what it would have cost")
para("**Method.** Every input is dated: company figures from reports published by 31 May, returns up to 30 June, so nothing an investor could not "
     "know on 1 July enters (30 inputs, listed with their dates in A2). We learn from the years 2015 to 2021 and check once on 2022 to 2024, "
     "years the models never saw.", before=4)

head("4  Results")
head("4(b)  Can a model forecast returns?", size=10, before=2)
table([
    ["Forecast (typical error, percentage points of 12-month return)", "Train", "Cross-validation", "Test 2022-24"],
    ["Naive forecast: the training-years average for every company", "29.16", "29.16", "37.20"],
    ["Linear regression (chosen on cross-validation)", "28.73", "28.88", "38.10"],
    ["Random forest", "28.11", "28.92", "37.93"],
    ["Gradient boosting", "28.28", "28.90", "37.84"],
], [9.0, 2.0, 3.0, 3.0], num_cols=(1, 2, 3), highlight=(1,), caption="Table 2. Forecast errors next to the naive forecast")
para("**No model beat the naive forecast on the years it had not seen, so the extra complexity of the tree models does not pay off.** "
     "An error of 37 to 38 percentage points on a one-year return means the forecasts cannot be used to size or rank positions; "
     "they also failed to put companies in the right order. The test years were unusually good (average +21.6% against +0.9% in training), "
     "which explains most of the gap to the training figures (A3).", before=3)

head("4(c)  Where did a good Environmental score pay?", size=10, before=4)
para("We compared each company only with companies of the same industry in the same year, region by region, before and from 2021 (Table 3; detail in A4). "
     "**An investor could have earned an ESG premium only in firms in Europe, from 2021 (+3.08 percentage points of 12-month excess return per standard "
     "deviation of the Environmental score; Holm-adjusted p = 0.018 with errors clustered by company, but p = 0.09 with its 4 formation years as the unit); "
     "no other region or period is distinguishable from zero, so this is a plausible, not a proven, premium, and it is a cross-sectional association, "
     "not a return shown to be tradable after costs.** In plain words: a European company about 17 score points above average earned about 3 percentage "
     "points a year more than its peers, but only in four years and only in one of fourteen region-period groups. With the revised scores the effect looks larger "
     "(+4.88), which is what hindsight does to a result.", after=1)
table([
    ["Region", "Before 2021", "From 2021", "Revised scores, before 2021", "Revised scores, from 2021"],
    ["Africa", "-0.07", "+0.75", "+0.93", "+2.40"],
    ["Asia", "+0.15", "+0.39", "+1.06", "+1.95 ∗"],
    ["Europe", "+0.47", "**+3.08 ∗∗**", "+1.59 ∗", "+4.88 ∗∗"],
    ["Latin America", "-1.19", "-2.94", "-0.05", "-1.33"],
    ["Middle East", "-0.92", "+0.28", "+0.43", "+2.75"],
    ["North America", "-0.40", "-0.61", "+0.93", "+0.99"],
    ["Oceania", "-0.24", "-0.80", "+0.73", "+0.79"],
], [3.4, 3.0, 3.0, 3.8, 3.8], num_cols=(1, 2, 3, 4), highlight=(3,), caption="Table 3. Extra 12-month return per standard deviation of the Environmental score, percentage points",
   note="∗ distinguishable from zero on its own; ∗∗ still after the Holm correction for testing 14 groups. Standard errors and intervals in A4.")

head("4(d)  Would a trading rule with an ESG filter have worked?", size=10, before=4)
para("Each July we bought the 10% of companies with the best forecast, held them for a year and paid trading costs (20 basis points per unit of turnover), "
     "from 2018 to 2024; the model was refitted each year on earlier years only. The ESG filter first removes companies below the 50th or 80th percentile of "
     "the Environmental score.", after=1)
table([
    ["Rule (84 months, after costs)", "Return % a year", "Volatility % a year", "Sharpe ratio", "Turnover", "Sharpe vs benchmark (95% interval)"],
    ["No filter", "9.39", "16.80", "0.457", "0.70", "+0.04 (-0.16 to +0.23)"],
    ["Filter: top half of scores", "9.59", "17.08", "0.464", "0.76", "+0.05 (-0.18 to +0.26)"],
    ["Filter: top 20% of scores", "11.39", "18.38", "0.533", "0.82", "+0.11 (-0.16 to +0.38)"],
    ["Equal-weight benchmark (no cost)", "8.77", "17.12", "0.419", "0.17", "benchmark"],
], [4.8, 2.0, 2.2, 1.8, 1.6, 4.6], num_cols=(1, 2, 3, 4), bold_rows=(4,), caption="Table 4. Backtest next to the equal-weight benchmark (cumulative returns: Figure 1)")
para("**The filter did not cost return, but the advantage over the benchmark cannot be told apart from luck**: every interval includes zero, and one in "
     "five to ten random selections of the same size did as well. The filter cost concentration (19 instead of 94 stocks) and trading. Its extra return "
     "came mostly from a few stocks in one year (2022); holding all high-score companies earned about the benchmark.", before=3)
figure("d1_cumulative_returns.png", 15.0, "Figure 1. Value of 1 invested in July 2018; rules after costs, benchmark without costs. Left: the chosen model with and without the ESG filter. Right: robustness checks with other forecasts.")

head("5  What would change with real data")
para("Four things would be harder in practice: **ratings disagree** (six major providers agree only 0.38 to 0.71; Berg, Kölbel and Rigobon, 2022), "
     "**providers revise past scores**, which here inflated the Europe effect from +3.08 to +4.88; **failed companies vanish quietly**, which here would "
     "have flattered the benchmark by 0.46 points a year; and **trading costs vary** with company size and market stress. Which conclusions would survive?", after=1)
table([
    ["Our conclusion", "With real data", "Why"],
    ["No model beats a simple average", "Likely survives", "One-year returns are hard to forecast; we found no skill in seven years of training data."],
    ["Check the data before any model", "Survives", "Real files fail differently, but the same checks (cross-checks between columns, publication dates) carry over."],
    ["Europe premium since 2021", "Does not survive as an investment case", "One group of fourteen, four years, one rating provider: it needs to hold on new years and other providers first."],
    ["The ESG filter costs nothing", "Does not survive", "Its gain came from one year; real high-score companies cluster in sectors, so a filter becomes a sector bet."],
], [4.2, 3.6, 9.2], caption=None)

head("6  Group members and roles")
para("**Beyeler Fabian:** data, modelling and analysis lead: data audit, pipeline, models, ESG analysis, backtest, notebook and results.json. "
     "**Lussi Laurin:** writing lead for this memo. **Griessen Jan:** presentation lead: slides and talk. Every member can explain every step of the analysis.")

# ============================================================ APPENDIX
page_break()
p = doc.add_paragraph(); r = p.add_run("Appendix"); r.bold = True; r.font.size = Pt(14); r.font.color.rgb = INK
para("All numbers come from the submitted notebook (Group_8_notebook.ipynb; cells headed \"(a) Step n\" and so on) and its results.json.", size=9)

head("A1  Data audit: detail")
para("Unit error: the 28 companies (302 company-years) made up all 100 of the largest company-years by market value before the fix and none after. "
     "Duplicates: the two copies of a month differ by at most 0.01 percentage points; 181 company-years had silently dropped out before the fix. "
     "Leaking column: its rank correlation with the 12-month return after formation is 0.682, with the 12 months before formation -0.008 and with the 12 months before that 0.005. "
     "Survivorship: the model samples also lose 302 company-years of companies that left mid-year. "
     "Limits: 65 Environmental, 72 Social and 77 Governance scores at exactly 0 or 100; the eight -95% returns are not in a company's last month, and nothing lies below -95%. "
     "Notebook (a) Steps 1 to 10.", size=9)
figure("a1_unit_error_two_clusters.png", 15.5, "Figure A1.1. The unit error: 28 companies form a second cluster about 1,000 times above the rest.")

head("A2  The 30 inputs and when each is known")
table([
    ["Inputs", "Known from"],
    ["Revenue growth and its previous-year value, profit margin, four ESG scores, log revenue, log market value", "Annual report, published 31 Mar to 31 May"],
    ["Industry (8) and region (6) indicators", "Fixed per company"],
    ["New: change in Environmental score, change in profit margin, log market value to revenue, log carbon intensity (gaps filled with the industry-year median), missing-figures flag", "Annual report, published 31 Mar to 31 May"],
    ["Past 12-month return; new: volatility of the 12 monthly returns before formation", "Returns up to 30 June"],
    ["Analyst_Outlook: excluded", "Not known on 1 July"],
], [12.0, 5.0], caption="Table A2.1. Inputs (notebook (a) Steps 8 and 9)")

head("A3  Forecasting: detail")
table([
    ["Model", "Train RMSE", "CV RMSE", "CV SD", "Test RMSE", "Train R2", "CV R2", "Test R2"],
    ["Naive forecast", "29.157", "29.159", "0.293", "37.198", "0.000", "-0.001", "-0.448"],
    ["Linear regression", "28.734", "28.876", "0.362", "38.104", "0.029", "0.019", "-0.519"],
    ["Random forest (tuned)", "28.106", "28.921", "0.290", "37.930", "0.071", "0.016", "-0.505"],
    ["Gradient boosting (tuned)", "28.282", "28.896", "0.317", "37.838", "0.059", "0.017", "-0.498"],
], [4.6, 1.7, 1.7, 1.4, 1.7, 1.6, 1.6, 1.6], num_cols=tuple(range(1, 8)), caption="Table A3.1. Full comparison (notebook (b) Step 2)",
   note="Cross-validation: five groups of companies inside 2015 to 2021. Tuning grid: random forest 150 trees, depth 3 or 6, minimum leaf 20 or 60 (chosen 6, 60); "
        "gradient boosting 100 trees, learning rate 0.03 or 0.1, depth 2 or 3 (chosen 0.03, 3). Linear regression has nothing to tune.")
para("Checks after the choice of model (none of them changed it): linear regression beats the naive forecast in 5 of 5 cross-validation groups, but the best of the "
     "three models changes from group to group; removing each test year's average, a zero forecast scores 30.91 and the models 31.23 to 31.40; the rank correlation of "
     "forecast and outcome is +0.07, -0.05 and -0.09 in 2022, 2023 and 2024; validated in time order inside 2015 to 2021, the naive forecast has the lowest error "
     "(30.46 vs 30.63 to 30.77). Notebook (b) Steps 5 and 6.", size=9)
figure("b1_errors_and_test_year_means.png", 16.5, "Figure A3.1. Left: train, cross-validation and test error next to the naive forecast. Right: average 12-month return by formation year.")
figure("b2_coefficients_and_importances.png", 16.5, "Figure A3.2. Largest standardised coefficients of the linear model and most important inputs of gradient boosting.")

head("A4  Where ESG paid: detail")
table([
    ["Region, from 2021 (point-in-time scores)", "Estimate", "Standard error", "95% interval"],
    ["Africa", "+0.75", "1.43", "-2.05 to +3.55"], ["Asia", "+0.39", "0.96", "-1.48 to +2.27"],
    ["Europe", "**+3.08**", "0.96", "**+1.20 to +4.96**"], ["Latin America", "-2.94", "1.66", "-6.19 to +0.31"],
    ["Middle East", "+0.28", "1.57", "-2.79 to +3.35"], ["North America", "-0.61", "1.19", "-2.95 to +1.72"],
    ["Oceania", "-0.80", "1.33", "-3.41 to +1.81"],
], [6.6, 2.6, 3.0, 4.8], num_cols=(1, 2, 3), highlight=(3,), caption="Table A4.1. Estimates with intervals (notebook (c) Step 2)",
   note="Intervals are not adjusted for the 14 groups. Europe from 2021: p = 0.0013 before and 0.018 after the Holm correction; 814 company-years, 223 companies. "
        "Year by year +0.35 (2021), +5.93, +1.81, +4.18; with the four years as the unit p = 0.090. The revision added to the scores correlates 0.161 with later returns.")
figure("c1_region_period_estimates.png", 16.5, "Figure A4.1. Estimates and 95% intervals by region and period, original and revised scores.")
figure("c2_europe_by_year.png", 11.0, "Figure A4.2. Europe, estimate by formation year with 95% interval.")

head("A5  Backtest: detail")
table([
    ["Check", "No filter", "Top half", "Top 20%", "Benchmark"],
    ["The rule, return % a year", "9.39", "9.59", "11.39", "8.77"],
    ["All companies above the filter at equal weight, no forecast", "n/a", "8.75", "8.88", "8.77"],
    ["Without formation year 2022 (72 months)", "6.05", "6.20", "6.58", "6.70"],
    ["Formation year 2022 alone, %", "31.7", "32.4", "45.2", "22.0"],
    ["Share of 1,000 random selections of the same size at least as good", "16%", "19%", "11%", "n/a"],
    ["Test years 2022 to 2024 only, return % a year", "21.92", "21.83", "25.28", "21.37"],
    ["Including formation year 2025 (6 months)", "7.74", "7.93", "9.06", "6.44"],
], [7.4, 2.4, 2.4, 2.4, 2.4], num_cols=(1, 2, 3, 4), caption="Table A5.1. What drives the result (notebook (d) Steps 2 and 6)",
   note="Benchmark on survivors only, 2018 to 2024: 9.22% vs 8.77%. Cost drag 0.28, 0.31 and 0.33 points a year. Gradient boosting instead of linear regression: 8.14% without a filter (Sharpe 0.390).")

head("A6  Methods beyond the course, and why we used them")
para("Most of our tools come from the course: linear regression, random forests, gradient boosting, cross-validation, robust standard errors, "
     "the bootstrap and feature importance. Where we went further, each step answers one question an investor would ask.", size=9.5)
table([
    ["Method", "What it does, in plain words", "Why it helps the decision"],
    ["Comparison with industry peers in the same year (industry-by-year fixed effects)", "Each company is compared only with companies of the same industry in the same year.", "A good score must not just stand in for a good sector or a good year."],
    ["Errors clustered by company", "Treats the years of one company as related evidence rather than independent observations (an extension of the robust errors from class).", "Prevents overconfidence: the same company appears in many years."],
    ["Holm correction", "Raises the bar for significance when many groups are tested at once (here 14).", "Among 14 tries, one can look good by luck; Holm guards against that."],
    ["Years as the unit (Fama-MacBeth)", "Estimates the effect separately for each year and tests the average over the years.", "Shows how much the result rests on few years: p = 0.09 with four years."],
    ["Walk-forward refitting", "Each year the model is trained only on earlier years, then used for the next one.", "Mimics a real investor: no information from the future."],
    ["Paired bootstrap of months, and block bootstrap", "Draws the 84 months again and again with replacement, the same months for rule and benchmark; the block version draws runs of 3 to 12 months.", "Shows how much the Sharpe advantage could move by chance; blocks keep the dependence between neighbouring months (interval no wider)."],
    ["Random-portfolio check", "Buys random stocks of the same number 1,000 times under the same rules.", "Tells whether the rule beats luck: 11% to 19% of random picks did as well."],
], [4.2, 6.6, 6.2], caption="Table A6.1. Methods beyond the course")

head("A7  Reproducibility, references and use of AI")
para("Notebook: Group_8_notebook.ipynb (runs top to bottom in Colab; fixed random seeds and fixed cross-validation groups). results.json is written by its last cell.", size=9)
para("Berg, F., Kölbel, J. F. and Rigobon, R. (2022). Aggregate Confusion: The Divergence of ESG Ratings. *Review of Finance* 26(6), 1315-1344. https://doi.org/10.1093/rof/rfac033", size=9)
para("Simulated ESG and stock-return dataset, EAIF course, Autumn Semester 2026, CC BY 4.0. https://github.com/umatter/EDFB/tree/main/data/esg2026", size=9)
para("**Use of AI.** As encouraged in the course, we used an AI assistant (Claude, Anthropic) to help draft and review code, check numbers against the notebook, "
     "and draft and edit text and slides. All analyses were run, checked and approved by the group; every number in this memo comes from the submitted notebook, "
     "and the group takes full responsibility for the content.", size=9)

doc.core_properties.title = "Group_8 decision memo: should we invest on ESG scores or a stock-picking model?"
doc.core_properties.author = "Group_8"
doc.save(OUT); print("saved", OUT)
