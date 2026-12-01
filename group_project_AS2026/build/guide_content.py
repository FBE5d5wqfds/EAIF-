# Presentation guide for Group_8 (all three members): every decision, slide by slide, script with speakers, Q&A.
# Plain language; numbers from the submission notebook (Group_8_notebook.ipynb) and the final deck (presentation/Group_8_slides.pdf).
import os
from reportlab.platypus import CondPageBreak
KEEP = ("draw", CondPageBreak(160))
KEEP_S = ("draw", CondPageBreak(90))   # script headings: keep with at least the first lines of their text   # start a heading on a new page when less than ~5 cm is left
THUMBS = os.environ.get("G8_THUMBS", "")
def slide_img(n, cap=None):
    return ("img", os.path.join(THUMBS, f"slide_{n}.png"), 0.82)

TITLE = "Presentation guide"
SUB = "Every decision and why, the slides one by one, the script for three speakers, and the questions to expect"

A, O, C = "Assignment", "Our choice", "Coaching"   # who set a decision

def decisions(rows):
    return ("tbl", [["Decision", "Set by", "What we did and why", "Alternative, and why not"]] + rows, [0.19, 0.11, 0.40, 0.30], 8.4)

BLOCKS = [
    ("callout", "**How to use this guide.** Part 1 lists every decision behind the analysis and the slides: what we chose, who set it "
     "(the assignment handout, the coaching, or our own choice) and what we did not do. Part 2 walks through the eight slides one by one: "
     "what each element shows and why it is there. Part 3 is the script, word for word, split between the three of us. Part 4 holds the "
     "questions to expect and what to do if something goes wrong. Every number comes from the submitted notebook. "
     "**Rule for the talk (lecturer, coaching):** we do not discuss how our method or results would behave with real data; that is in the memo only."),

    KEEP, ("h2", "The talk at a glance"),
    ("tbl", [["Slide", "Title on the slide", "Speaker", "Time", "Until"],
        ["1", "Can ESG scores and machine learning earn an investor a premium?", "Jan", "0:40", "0:40"],
        ["2", "Four questions, tested on a simulated panel of 1,376 firms", "Jan", "0:45", "1:25"],
        ["3", "Seven data problems: one would have faked an edge", "Jan", "1:25", "2:50"],
        ["4", "No model beats the naive forecast out of sample", "Fabian", "1:05", "3:55"],
        ["5", "Environmental score: only Europe from 2021 stands out", "Fabian", "1:20", "5:15"],
        ["6", "A backtest with an ESG floor: no edge beyond noise", "Fabian", "1:20", "6:35"],
        ["7", "Our recommendation: do not invest on this evidence", "Laurin", "1:10", "7:45"],
        ["8", "Conclusion: we would not allocate on this evidence", "Laurin", "0:15", "8:00"],
    ], [0.07, 0.55, 0.13, 0.12, 0.13], 8.8),
    ("small", "The split follows the roles in the memo: Jan (presentation lead) opens and explains the data, Fabian (analysis lead) presents the three results, "
     "Laurin (writing lead) draws the conclusions, as in the memo. In the questions, each of us must be able to answer on every slide."),

    # ================================================================== PART 1
    ("h1", "Part 1. Every decision, and why"),
    ("p", "The lecturer told us in the coaching that any method is fine **if we can argue why it helps**. This part gives that argument for each choice. "
     "The column *Set by* matters: when a choice was fixed by the assignment, say so; when it was ours, give the reason."),

    KEEP, ("h2", "1.1 The basic set-up"),
    decisions([
        ["Who we are in the story", O, "An investor who decides once a year on **1 July** and holds the chosen shares for 12 months (July to June). It turns every question into a decision a committee could take.", "A purely statistical question (is there a relationship?) would not tell an investor what to do."],
        ["What may be used on 1 July (the decision-time rule)", A, "Only what was published before 1 July: the annual report of the previous fiscal year (published 31 Mar to 31 May) and returns up to 30 June. Anything later is **leakage** and makes results look better than they could ever be.", "None: this is the core rule of the assignment."],
        ["Training and test years", A, "Learn on formation years 2015 to 2021, test once on 2022 to 2024. The test years are opened once, like an exam paper.", "A random split would put a firm's neighbouring years on both sides; the model would recognise firms instead of forecasting."],
        ["What we forecast", A + " / " + C, "In (b) the total 12-month return; in (c) the 12-month **excess** return (return minus the safe rate), as confirmed in the coaching of 27 Oct.", "Using one target everywhere would deviate from the handout's wording for (c)."],
        ["Which file of firms", O, "The full panel of all 1,376 firms, including the 389 that left. Firms that leave count until their last month.", "The 'current universe' file holds survivors only and would flatter returns (problem 4 of the audit)."],
    ]),

    KEEP, ("h2", "1.2 The data audit (task a)"),
    ("p", "We checked all five files before building anything. Each effect on the right is measured one problem at a time, so the effects do not add up."),
    decisions([
        ["Revenue and market value 1,000 times too large for 28 firms", O, "Divide both by 1,000. **Found by** comparing carbon, water and energy with sales: for these 28 firms sales were 1,000 times too large for their footprint in every year. Mean market value falls from 213,205 to 14,108 USD million.", "A size cut-off (sales above 100,000) flags 36 firms; the 8 extra ones are genuinely large and only cross the cut-off in some years. Dividing them would create a new error."],
        ["300 monthly returns appear twice", O, "Keep one copy (the two differ by at most 0.01 points). 181 firm-years had silently dropped out of the model data because of it; firm-years with 12 months rise from 9,002 to 9,182.", "Averaging the copies changes nothing; dropping both loses real data."],
        ["Analyst_Outlook behaves as if it contains next year's return", O, "**Never used.** It matches the next 12-month return with a rank correlation of 0.68 and earlier windows with about 0. A random forest with it scores a test error of 29.1 instead of 37.6. No investor had it on 1 July.", "Keeping it would have produced a false forecasting edge: the most dangerous problem, so it is highlighted on slide 3."],
        ["The current-universe file holds survivors only (987 of 1,376)", O, "Use the full panel. The benchmark earns 4.62% a year on all firms but 5.18% on survivors (2015 to 2025).", "Testing on survivors hides failures and flatters every rule."],
        ["Restated ESG scores behave as if revised with hindsight", O, "Use the point-in-time scores (what investors saw). Rank correlation with the next excess return: 0.010 point-in-time vs 0.056 restated; what the revision added correlates 0.16 with later returns. The restated scores are used only in (c), as the handout asks, to show the difference.", "Using restated scores would promise returns nobody could have earned."],
        ["Carbon, water and energy missing in 13.2% of rows, more for low scorers", O, "Keep the rows, fill the gap with the median of the same industry and fiscal year, add a 'missing' flag. Missing rows have lower scores (47.2 vs 56.5), so they are not missing at random. Test error 38.10 vs 38.05 without these inputs.", "Dropping the rows would tilt the sample towards greener firms."],
        ["Scores at exactly 0 or 100 (213 rows); 8 returns of exactly -95%", O, "Keep and document. The -95% returns are not in a firm's last month (so not delisting) and nothing lies below -95%; they are 8 of about 172,000 returns. Test error 38.10 vs 38.00 without the 94 training rows at the limits.", "Removing them changes almost nothing and we cannot tell them from real values. The coaching left this open ('any method if argued')."],
    ]),

    KEEP, ("h2", "1.3 The inputs (features)"),
    decisions([
        ["How many inputs", A + " / " + O, "30 inputs, each with the date from which it is known (memo A2). The handout asks for at least three new ones; we added six.", "Fewer inputs would be easier to explain but would not meet the task."],
        ["The six new inputs", O, "Change in Environmental score, change in profit margin, market value relative to revenue (log), carbon intensity (log), a 'carbon missing' flag, and the volatility of the 12 monthly returns before 1 July. Each is known on 1 July and has an economic story (improvers, profitability trend, valuation, footprint, disclosure, risk).", "Inputs built from future data or from the leaking column were ruled out by the decision-time rule."],
        ["Industry and region", A, "As indicator (0/1) columns, as in the starter notebook, so a linear model can use them.", "-"],
    ]),

    KEEP, ("h2", "1.4 Forecasting models (task b)"),
    decisions([
        ["Which models", A + " / " + O, "Linear regression on standardised inputs (required), plus **both** tree models: a random forest and gradient boosting. Both tree models were allowed; using both shows whether either kind of complexity helps.", "One tree model only would leave the question open for the other."],
        ["The naive forecast", A, "Predict the training-years average 12-month return (+0.9%) for every firm. Every model must beat it, otherwise it has no skill.", "-"],
        ["How we chose the model", A, "On **cross-validation** inside the training years only: 5 groups of companies, learn on 4, check on the fifth, rotate. Linear regression won, but the three models were within 0.05 points: a tie.", "Choosing on the test years would flatter the winner (gradient boosting had the lowest test error, 37.84, but we did not pick it)."],
        ["Groups by company, fixed assignment", O, "Each company sits in exactly one group (company rank modulo 5), so the result is the same on every computer and scikit-learn version. On an early Colab run, a random grouping had flipped the near-tie.", "Grouping by row would put a company in both learning and checking; it would be recognised, not forecast."],
        ["Tuning", O, "Small grids for the two tree models (random forest: 150 trees, depth 3 or 6, leaf 20 or 60; gradient boosting: 100 trees, learning rate 0.03 or 0.1, depth 2 or 3), chosen by cross-validation. Linear regression has nothing to tune.", "Larger grids took too long on Colab and the differences were far below the noise (fold spread about 0.3)."],
        ["Extra checks (after the choice, not used to choose)", O, "Fold by fold, linear beats the naive forecast in 5 of 5 groups but the best model changes; validated in time order, the naive forecast wins (30.46 vs 30.63 to 30.77); rank correlation by test year +0.07, -0.05, -0.09.", "Without them, 'a tie' would be an assertion rather than a measurement."],
    ]),

    KEEP, ("h2", "1.5 Where ESG pays (task c)"),
    decisions([
        ["The measure", A, "The previous fiscal year's Environmental score, **standardised within each year** (1 SD is about 17 score points), against the next 12-month excess return.", "Raw scores drift over the years; standardising compares firms within the same year."],
        ["Compare with peers", A, "Every firm is compared only with firms of the **same industry in the same year** (industry-by-year controls).", "Without it, a good score could just stand in for a good sector or a good year."],
        ["Regions and periods", A + " / " + C, "7 regions, before 2021 and from 2021, split by formation year (confirmed in the coaching): 14 cells.", "-"],
        ["Uncertainty", O, "Standard errors clustered by company (the same firm appears in many years). The handout allows bootstrap or clustered errors; clustering is the direct extension of the robust errors from class.", "Plain errors would treat the years of one firm as independent and overstate certainty."],
        ["Many cells tested", O, "**Holm correction** over the 14 cells: Europe from 2021 still passes (p = 0.018; 0.0013 before correction).", "Without it, one of 14 cells can look good by luck alone."],
        ["How many independent years", O, "We also estimated the effect year by year (years as the unit, Fama-MacBeth): p is about 0.09 with only four years. We report **both** numbers: plausible, not proven.", "Reporting only p = 0.018 would hide that the result rests on four years."],
        ["Words we use", O, "'Associated with' and 'distinguishable from zero', never 'causes'. Peer comparison does not prove cause.", "'ESG causes higher returns' would overclaim."],
    ]),

    KEEP, ("h2", "1.6 Backtest (task d)"),
    decisions([
        ["The rule", A, "Each 1 July rank firms by the forecast of the selected model (linear regression), refitted each year on earlier years only (walk-forward), hold the top 10% for 12 months.", "-"],
        ["Costs", A, "20 basis points per unit of one-way turnover, as in the starter notebook.", "Higher costs would only lower the rules further: the conclusion would not change."],
        ["ESG floor", A, "Before ranking, remove firms below the 50th or the 80th percentile of the Environmental score of that year.", "-"],
        ["Tuning in the backtest", O, "Tune once on the training years and keep that setting (the handout allows both ways) (it only matters for the gradient-boosting check; linear regression has nothing to tune). The handout accepts this if we say so.", "Re-tuning each year is cleaner but slower; with linear regression selected it changes nothing."],
        ["Years", O, "Formation years 2018 to 2024 (84 months). 2015 to 2017 are needed to train the first model. 2025 has only 6 months of returns: left out; with it every rule and the benchmark fall 1.6 to 2.3 points and the ranking stays.", "Including a 6-month year would mix a half year into annual figures."],
        ["Benchmark", A, "Equal-weight benchmark of all firms, full panel, no cost (as in the starter).", "A survivors-only benchmark would be 0.46 points a year higher (9.22% vs 8.77%)."],
        ["Is the gain luck?", A + " / " + O, "Bootstrap of the Sharpe difference (5,000 redraws of the 84 months, the same months for rule and benchmark, fixed seed) as asked; we added a block bootstrap (runs of 3 to 12 months; interval no wider) and 1,000 random portfolios of the same size.", "One interval alone would not show whether stock picking beats random picking."],
        ["Robustness, clearly labelled", O, "Gradient boosting instead of linear regression (8.14% a year, Sharpe 0.390) and a linear variant; shown in the memo appendix, not used to choose.", "Switching to the variant that looks best afterwards would be choosing on the test period."],
    ]),

    KEEP, ("h2", "1.7 The recommendation"),
    ("p", "**Do not allocate capital to an ESG-score or model-based rule on this evidence; revisit only if the Europe effect holds out of sample.** "
     "Four reasons, one per task: the data needed cleaning before anything else (one column would have faked an edge); no model beat the naive forecast; "
     "the ESG signal is weak and local (one cell of 14, four years); the backtest advantage cannot be told apart from luck and comes mostly from one year (2022). "
     "Slide 7 also says what would change our mind, so the recommendation is a clear 'no' without being a 'never'."),

    KEEP, ("h2", "1.8 Decisions about the slides"),
    ("tbl", [["Decision", "Why"],
        ["8 slides, 8 minutes, title and closing slide included", "Handout: at most 8 slides. Coaching (19 Nov): 8 minutes is right, title and closing slides are fine."],
        ["Message titles ('No model beats the naive forecast out of sample')", "The audience gets the conclusion even if they only read the titles."],
        ["Numbered badge on every content slide (02 to 07)", "When someone asks about 'slide 5', everybody looks at the same slide."],
        ["One yellow highlight per slide, explained in the caption", "Coaching: uniform chart colours and every highlight explained. Yellow always means 'the key result of this slide'; greys and slate for the rest."],
        ["'Naive forecast' defined on slide 4", "Coaching: the word needed an explanation where it is used."],
        ["ESG chart only from 2021, with 95% interval lines", "Coaching: the ESG slide was too busy. Before 2021 nothing differs from zero (said in the caption); the full table is in the memo."],
        ["3.08, never 3.1", "Coaching: the same number everywhere (notebook, results.json, memo, slides)."],
        ["Slide 7 = recommendation and lessons", "Coaching: end with what the committee should do. Real-data questions are not discussed in the talk (lecturer's rule); they are in memo section 5."],
        ["'Simulated' card and data citation at the bottom of every slide", "The handout requires that the data be stated as simulated and cited with its CC BY 4.0 licence."],
        ["Dark title and closing slides, BFH colours, Calibri", "A clear start and end; same look as the memo."],
    ], [0.42, 0.58], 8.6),

    KEEP, ("h2", "1.9 Words to know"),
    ("tbl", [["Word", "In one sentence"],
        ["Leakage", "Using information the investor did not have on the decision date."],
        ["Formation year", "The year of the 1 July on which the portfolio is formed; it uses the report of the previous fiscal year."],
        ["Point-in-time vs restated", "The score as published at the time vs the score as it looks when downloaded today."],
        ["Naive forecast", "Predict the training average for every firm; every model must beat it."],
        ["RMSE", "The typical size of a forecast error, here in percentage points of 12-month return."],
        ["Cross-validation", "Checking a model on groups of companies it did not learn from, to choose between models fairly."],
        ["Rank correlation", "Whether a forecast puts firms in the right order (1 = perfect, 0 = no order)."],
        ["1 SD (standard deviation)", "How far a score is from the year's average; 1 SD of the Environmental score is about 17 points."],
        ["Percentage points (pp)", "A difference between two percentages: 12% vs 9% is 3 percentage points."],
        ["p-value", "How surprising the result would be if there were no effect; small means surprising."],
        ["Clustered standard errors", "Errors that treat the years of one company as related evidence."],
        ["Holm correction", "A stricter bar when many cells are tested, so a lucky hit does not count."],
        ["95% interval", "The range in which the true value plausibly lies; if it contains zero, the effect is not distinguishable from zero."],
        ["Excess return", "Return minus what a safe account paid."],
        ["Basis point (bp)", "0.01 percentage points; 20 bp = 0.2%."],
        ["Turnover", "The share of the portfolio replaced at a rebalancing."],
        ["Sharpe ratio", "Excess return per unit of risk (volatility), per year."],
        ["Bootstrap", "Redraw the 84 months thousands of times to see how much a result moves by chance."],
        ["Random portfolios", "Pick the same number of stocks at random 1,000 times under the same rules, to see how often luck does as well."],
    ], [0.27, 0.73], 8.6),

    # ================================================================== PART 2
    ("h1", "Part 2. The slides one by one"),
    ("p", "For each slide: what it is for, what every element shows, how to read the chart, and where the numbers come from. Notebook steps are named as in the notebook headings, for example '(b) Step 2'."),

    ("pb",),
    ("h2", "Slide 1: title (Jan)"),
    slide_img(1, "Slide 1."),
    ("tbl", [["Element", "What it shows and why it is there"],
        ["Question as title", "The assignment question in plain words. Everything after this answers it."],
        ["Group and names, date", "The handout asks for the group name and members."],
        ["Yellow answer box", "The whole answer in one sentence, before any detail: seven data problems; no model beat the naive forecast; Europe from 2021 only, plausible not proven; no backtest edge beyond noise; we would not allocate. The audience knows where the talk is going."],
    ], [0.25, 0.75], 8.6),
    ("p", "**Purpose:** answer first, explain afterwards (the same order as a decision memo). **Take-away:** a clear 'no'."),

    ("pb",),
    ("h2", "Slide 2: four questions and the data (Jan)"),
    slide_img(2, "Slide 2."),
    ("tbl", [["Element", "What it shows and why it is there"],
        ["Four numbered questions", "The four tasks (a) to (d) in investor language, each with its method in grey. The numbers 1 to 4 come back as slides 3 to 6."],
        ["1,376 firms (389 leave early)", "Size of the data; the 389 leavers are why survivorship matters (slide 3)."],
        ["84 months", "The backtest window: formation years 2018 to 2024, July 2018 to June 2025."],
        ["5 files", "Panel, restated scores, monthly returns, market data (factors), current universe: the audit on slide 3 covers all five."],
        ["Simulated (dark card)", "The data are simulated by the course; the handout requires saying so and citing the licence (footer)."],
    ], [0.25, 0.75], 8.6),
    ("p", "**Purpose:** frame the talk and show the data. **Careful:** say that the data are simulated, but do not discuss what would happen with real data."),

    ("pb",),
    ("h2", "Slide 3: audit and pipeline (Jan)"),
    slide_img(3, "Slide 3."),
    ("tbl", [["Element", "What it shows and why it is there"],
        ["Table, three columns", "The seven problems, the treatment, and the effect on one headline number (the handout's audit format; the lecturer suggested one audit slide). Details of each row are in Part 1.2."],
        ["Yellow row: Analyst_Outlook", "The most dangerous problem: it would have produced a false edge (test error 29.14 instead of 37.59). It is why the title says 'one would have faked an edge'."],
        ["Pipeline strip", "The decision-time rule as a timeline: report published 31 Mar to 31 May, portfolio formed on 1 July, held July to June."],
        ["Text right of the strip", "Training 2015 to 2021, test 2022 to 2024 (only for reporting); 30 inputs, 6 new, each dated; cross-validation in 5 groups of companies."],
    ], [0.25, 0.75], 8.6),
    ("p", "**How to read the effects:** each effect is measured with only that one problem changed. Example: 'Mean market cap 213,205 to 14,108' means the average firm looked 15 times bigger before the fix. "
     "**Sources:** notebook (a) Steps 1 to 10; audit table at the end of (a). **Take-away:** the data needed cleaning before any model."),

    ("pb",),
    ("h2", "Slide 4: models (Fabian)"),
    slide_img(4, "Slide 4."),
    ("tbl", [["Element", "What it shows and why it is there"],
        ["Bar chart", "For each of four forecasts three bars: training error (light grey), cross-validation error (mid grey), test error 2022 to 2024 (slate). Lower is better."],
        ["Naive forecast bar (first group)", "The bar to beat. Its test error, 37.2, is the yellow-highlighted bar."],
        ["Caption", "Defines the naive forecast (+0.9% for every firm) and RMSE, and explains the yellow bar (coaching feedback)."],
        ["Dark card 'Naive wins: 37.2'", "The result: every model has a larger test error (37.8 to 38.1)."],
        ["Card '+21.6% vs +0.9%'", "Why test errors are much larger than training errors: the test years were strong. A naive forecast that knew each test year's mean would score 30.9."],
        ["Card 'Tie: 0.05'", "The three models are within 0.05 points in cross-validation, much less than the fold spread (about 0.3); and they cannot rank firms (rank correlation about -0.02)."],
    ], [0.25, 0.75], 8.6),
    ("tbl", [["Forecast", "Train", "Cross-validation", "Test 2022-24"],
        ["Naive forecast", "29.16", "29.16", "**37.20**"], ["Linear regression (selected)", "28.73", "28.88", "38.10"],
        ["Random forest (tuned)", "28.11", "28.92", "37.93"], ["Gradient boosting (tuned)", "28.28", "28.90", "37.84"]], [0.46, 0.18, 0.18, 0.18], 8.6),
    ("p", "**How to read it:** training errors are lowest because the models have seen those firms; cross-validation is the fair comparison used to choose; the test is the exam. "
     "The models look slightly better in training and slightly worse in the test: classic overfitting with no real skill. **Source:** (b) Step 2. **Take-away:** complexity did not pay off."),

    ("pb",),
    ("h2", "Slide 5: Environmental score (Fabian)"),
    slide_img(5, "Slide 5."),
    ("tbl", [["Element", "What it shows and why it is there"],
        ["Horizontal bars, one per region", "Formation years from 2021: the extra 12-month excess return, in percentage points, of a firm 1 SD (about 17 points) better on the Environmental score than its same-industry, same-year peers. The value is in the label (Europe +3.08)."],
        ["Black lines", "95% confidence intervals. If a line crosses zero, the region is not distinguishable from zero."],
        ["Yellow bar: Europe", "The only cell of 14 that passes the Holm correction. Interval 1.20 to 4.96, entirely above zero."],
        ["Latin America", "Second-longest bar (-2.94), but its interval (-6.19 to +0.31) crosses zero."],
        ["Caption", "Before 2021 no region differs from zero (Europe +0.47), which is why only 'from 2021' is shown; explains yellow, the lines, the peer comparison and SD."],
        ["Card '+3.08 pp'", "The headline number with its interval."],
        ["Card 'p 0.018 / 0.09'", "Both tests: 0.018 after Holm with company-clustered errors; about 0.09 with the four years as the unit. Hence 'plausible, not proven'."],
        ["Card '+4.88 vs +3.08'", "With restated scores the effect looks larger: what hindsight does to a result. Investors only had the point-in-time scores."],
    ], [0.25, 0.75], 8.6),
    ("p", "**How to read it:** the bar's length is the effect, the line its uncertainty; only a line that stays on one side of zero counts. "
     "Year by year, Europe is +0.35 (2021), +5.93 (2022), +1.81 (2023), +4.18 (2024); 814 firm-years of 223 firms. **Source:** (c) Steps 2 to 6. "
     "**Take-away:** a weak, local association, not a proven premium and not shown to be tradable."),

    ("pb",),
    ("h2", "Slide 6: backtest (Fabian)"),
    slide_img(6, "Slide 6."),
    ("tbl", [["Element", "What it shows and why it is there"],
        ["Line chart", "Value of 1 invested in July 2018 for the three rules (after costs) and the benchmark (no cost), month by month until June 2025."],
        ["Yellow line", "The best rule: floor at the 80th percentile (only the top 20% of Environmental scores may be bought). Black: the equal-weight benchmark."],
        ["Table", "Per rule over 84 months: return and volatility per year, Sharpe ratio, turnover. The floor rules earn more but also swing more and trade more."],
        ["Dark card '+0.11 Sharpe'", "Best rule minus benchmark: +0.11, but the 95% bootstrap interval runs from -0.16 to +0.38 and includes zero."],
        ["Card 'Floor: no return cost'", "The floor did not cost return, but it cost concentration (19 vs 94 stocks) and trading. All firms above the 80th percentile earn 8.9% (benchmark 8.8%); without formation year 2022 every rule trails the benchmark."],
    ], [0.25, 0.75], 8.6),
    ("tbl", [["Rule (84 months)", "Return % p.a.", "Volatility % p.a.", "Sharpe", "Turnover", "Sharpe vs benchmark (95% interval)"],
        ["No floor", "9.39", "16.80", "0.457", "0.70", "+0.04 (-0.16 to +0.23)"],
        ["Floor 50th percentile", "9.59", "17.08", "0.464", "0.76", "+0.045 (-0.18 to +0.26)"],
        ["Floor 80th percentile", "11.39", "18.38", "0.533", "0.82", "+0.11 (-0.16 to +0.38)"],
        ["Benchmark (no cost)", "8.77", "17.12", "0.419", "0.17", "-"]], [0.26, 0.12, 0.13, 0.1, 0.1, 0.29], 8.4),
    ("p", "**How to read it:** the yellow line ends highest, but most of the gap opens in one year (formation year 2022: +45.2% for the best rule against +22.0% for the benchmark). "
     "11% to 19% of random portfolios of the same size did as well. **Source:** (d) Steps 2, 3 and 6. **Take-away:** no edge beyond noise; the floor is not a free lunch."),
    ("small", "Note: the memo rounds the 50th-percentile Sharpe difference to +0.05; the exact value is +0.045. The slides do not show it. If asked, give the exact value."),

    ("pb",),
    ("h2", "Slide 7: recommendation (Laurin)"),
    slide_img(7, "Slide 7."),
    ("tbl", [["Element", "What it shows and why it is there"],
        ["Title", "The decision for the committee: do not invest on this evidence."],
        ["Four lessons (left)", "One lesson per task, each with its proof in one line: check data first (29.1 vs 37.6); complexity did not buy accuracy; the ESG signal is weak and local (+3.08, four years); the floor is not a free lunch (one year, 2022)."],
        ["'What would change our mind' (right)", "Four testable conditions. They turn 'no' into 'not now' and show we know what evidence would be needed."],
        ["Dark recommendation bar", "The recommendation in one sentence: do not allocate now; revisit only if the Europe effect holds out of sample."],
    ], [0.25, 0.75], 8.6),
    ("p", "**Careful:** this slide stays with our results. Do not talk about real-world ESG ratings, other data providers or real trading costs; if asked, point to memo section 5."),

    ("pb",),
    ("h2", "Slide 8: conclusion (Laurin)"),
    slide_img(8, "Slide 8."),
    ("p", "The four findings once more in one line each (01 to 04), the conclusion as title, and the invitation to ask questions. It stays on screen during the questions, "
     "so the committee sees our answer the whole time."),

    # ================================================================== PART 3
    ("pb",),
    ("h1", "Part 3. The script, word for word"),
    ("small", "About 1,020 words at a calm 130 words a minute, so about 8 minutes. *Italics in square brackets* are stage directions, not spoken. "
     "Times are cumulative. The handover sentences are part of the script; say them, they keep the talk as one story."),

    KEEP_S, ("h2", "Jan: slide 1, title (until 0:40)"),
    ("p", "Hello. We are Group 8: Fabian Beyeler, Laurin Lussi and I am Jan Griessen. Our question is simple: can an investor use ESG scores, "
     "or forecasts built on them, to earn extra return, and can the data be trusted for that purpose? *[point to the yellow box]* Our short answer is here: "
     "the data had seven problems, no model beat a naive forecast, the Environmental score went with higher returns only in Europe from 2021, and the backtest "
     "edge cannot be told apart from noise. We would not invest on this evidence. Here is why."),
    KEEP_S, ("h2", "Jan: slide 2, questions and data (until 1:25)"),
    ("p", "We asked four questions. First, can the data be trusted? Second, can a model forecast twelve-month returns better than simply using the average? "
     "Third, where, if anywhere, was the Environmental score associated with higher returns? And fourth, does a trading rule with costs and an ESG floor beat an "
     "equal-weight benchmark? *[point to the cards]* The data comes from the course: 1,376 firms over fiscal years 2012 to 2025, in five files. Our backtest "
     "covers 84 months, from July 2018 to June 2025. The data is simulated by the course, and it is cited at the bottom of every slide."),
    KEEP_S, ("h2", "Jan: slide 3, seven data problems (until 2:50)"),
    ("p", "Before any model, we checked all five files and found seven problems. *[point to the yellow row]* The most dangerous one is this column, Analyst_Outlook. "
     "It matches the next year's return with a rank correlation of 0.68, and earlier years with about zero. A model that uses it cuts the forecast error from 37.6 to 29.1, but no investor had it on 1 July, so we removed it. "
     "The other problems: 28 firms report sales and market value about a thousand times too high; we saw it because their carbon, water and energy figures "
     "fit their real size, and we corrected it. 300 monthly returns appeared twice. The list of current firms contains only survivors, so we used all firms. "
     "And the restated ESG scores behave as if they contain hindsight, so we used the original ones. *[point to the pipeline]* Everything follows one rule: "
     "the annual report is out by the end of May, we decide on 1 July and hold for twelve months. We learn from 2015 to 2021 and test on 2022 to 2024. "
     "*[handover]* With clean data, Fabian will now show what the models could do."),
    KEEP_S, ("h2", "Fabian: slide 4, models (until 3:55)"),
    ("p", "Thank you, Jan. We compared linear regression with two tree models, a random forest and gradient boosting, each next to a naive forecast. "
     "*[point to the caption]* The naive forecast simply predicts the average return of the training years, plus 0.9 percent, for every firm; a model is only "
     "useful if it beats that. Cross-validation picks linear regression, but the three models are within 0.05 points: a tie. *[point to the yellow bar]* "
     "On the test years, no model beats the naive forecast: 37.2 for the naive forecast, against 37.8 to 38.1 for the models. The error is much higher "
     "than in training mainly because the test years were strong: an average twelve-month return of 21.6 percent, against 0.9 percent in training. And the "
     "models cannot rank firms either: the rank correlation is about minus 0.02. So the extra complexity of the tree models does not pay off."),
    KEEP_S, ("h2", "Fabian: slide 5, Environmental score (until 5:15)"),
    ("p", "Next we asked where a better Environmental score went with higher returns. For each region and period we compared every firm with peers in the same "
     "industry and the same year. Before 2021, no region is distinguishable from zero, so the chart shows the years from 2021. *[point to the yellow bar]* "
     "One cell stands out: Europe from 2021. A firm about 17 score points better than average earned 3.08 percentage points more over the next twelve months "
     "than its peers. The black line is the 95 percent confidence interval; for Europe it runs from 1.20 to 4.96 and stays above zero. *[point to Latin America]* "
     "Latin America has the second-longest bar, but its interval crosses zero. How sure are we about Europe? After correcting for the fourteen cells, p is 0.018. "
     "But if we treat each of the four years as one piece of evidence, p is about 0.09. So: plausible, not proven, and an association, not a return shown to be "
     "tradable. With the restated scores the estimate jumps to 4.88: that is what hindsight does to a result."),
    KEEP_S, ("h2", "Fabian: slide 6, backtest (until 6:35)"),
    ("p", "Finally, a trading rule. Each 1 July we ranked firms by the forecast, trained only on earlier years, bought the top ten percent, held them for twelve "
     "months and paid 20 basis points of trading costs per unit of turnover, from 2018 to 2024. The ESG floor first removes firms with a low Environmental score. "
     "*[point to the yellow line]* The yellow line is the best rule, the black line the benchmark. The rules earned 9.4, 9.6 and 11.4 percent a year, against "
     "8.8 percent for the benchmark. That looks good, but the best rule's Sharpe advantage, plus 0.11, has a 95 percent range from minus 0.16 to plus 0.38. "
     "It includes zero, so we cannot tell it from luck, and 11 to 19 percent of random portfolios of the same size do at least as well. *[point to the floor card]* "
     "The floor did not cost return, but it cost concentration and trading, and without 2022 every rule is below the benchmark. *[handover]* Laurin will now tell you what we recommend."),
    KEEP_S, ("h2", "Laurin: slide 7, recommendation (until 7:45)"),
    ("p", "Thank you, Fabian. So what do we recommend to the investment committee? Do not invest on this evidence. Four things we learned. *[point to the left column]* "
     "First, check the data before building any model: one column carried next year's return, and on its own it would have produced a forecasting edge that "
     "does not exist. Second, complexity did not buy accuracy: no model beat the simple average forecast. Third, the ESG signal is weak and local: only "
     "European firms from 2021, plus 3.08 percentage points, on four years of data. Fourth, an ESG floor is not a free lunch: its extra return came mostly from "
     "a few stocks in one year. *[point to the right card]* What would change our mind? If the Europe effect holds on the next years of data, if a model "
     "forecasts better than the simple average on years it has not seen, if a rule beats the benchmark by more than random portfolios do, and if that advantage "
     "does not depend on a single year. Until then: do not allocate."),
    KEEP_S, ("h2", "Laurin: slide 8, conclusion (until 8:00)"),
    ("p", "To sum up: we would not allocate on this evidence. Thank you; we are happy to take your questions."),

    KEEP_S, ("h2", "Rehearsal plan"),
    ("bul", [
        "Rehearse at least twice in full with a timer, standing, with the PDF on the screen and the handovers spoken. Each speaker checks their own end time against the table at the top.",
        "If you are late by more than 15 seconds at a handover, the next speaker shortens: Fabian drops the rank-correlation sentence (slide 4) and the restated sentence (slide 5); Laurin never skips slide 7.",
        "Learn the key sentence of each slide by heart (its title); read the rest from memory, not from the slide.",
        "Point at the yellow element when you say the key number: it is the same element the caption explains.",
        "Each of us reads the whole script once: if someone is ill, the others take over from the next slide.",
    ]),

    # ================================================================== PART 4
    ("h1", "Part 4. Questions to expect"),
    ("p", "Answer in two or three sentences: start with the number, then say what it means. First answerer: the speaker of that slide; anyone may add. "
     "If you do not know: \"We did not test that; what we can say is ...\". Never guess a number."),
    KEEP, ("h2", "Data and audit (first: Jan)"),
    ("tbl", [["Question", "Answer"],
        ["How did you find the unit error?", "Carbon, water and energy grow with a firm's sales. For 28 firms the sales were about 1,000 times too big for their footprint, in every year. So only sales and market value were wrong, and we divided them by 1,000."],
        ["A cut-off ('sales above 100,000') gives 36 firms. Why only 28?", "The 8 extra firms are genuinely large: their carbon per unit of sales is normal for their industry, and most cross 100,000 only in some years. Dividing them would create a new error."],
        ["How do you know Analyst_Outlook leaks?", "It matches the next 12-month return with a rank correlation of 0.68 and earlier periods with about zero. A real forecast is never that good. We say it behaves as if it contains next year's return; we cannot see how it was made."],
        ["What about the eight -95% returns?", "Exactly eight, nothing below -95%, none in a firm's last month, so they are not delisting returns. We cannot tell them from real returns, so we kept and documented them; 8 of about 172,000."],
        ["Why not drop rows with missing carbon data?", "They are not missing at random: those firms have lower scores (47.2 vs 56.5). Dropping them would tilt the sample towards greener firms."],
        ["Slide 3 says 213 rows at 0 or 100, but the effect uses 94. Why?", "213 rows in the whole panel; 94 of them in the training years. The effect leaves out those 94 training rows (test error 38.10 to 38.00)."],
        ["Why the original scores and not the restated ones?", "On 1 July an investor only had the original score. The restated version fits later returns better, as if revised with hindsight."],
    ], [0.34, 0.66], 8.6),
    KEEP, ("h2", "Models (first: Fabian)"),
    ("tbl", [["Question", "Answer"],
        ["Why linear regression when gradient boosting had the lowest test error?", "We choose on cross-validation only, before looking at the test years; choosing on the test would flatter it. The three models were within 0.05 points anyway."],
        ["Why is the test error so much higher than in cross-validation?", "The test years were strong (+21.6% against +0.9% in training). A forecast that knew each test year's average would score 30.9 instead of 37.2. And the models cannot rank firms (about -0.02)."],
        ["Why is R squared (R2) negative?", "R squared compares with the test years' own average. All forecasts sit near the training average, far below +21.6%, so everything, even the naive forecast, looks bad on that scale."],
        ["So are the models useless?", "On this data they show no skill out of sample. That is common for 12-month stock returns, and the assignment accepts it as a result."],
        ["Fold spread 'about 0.3': of which model?", "The spread across the five groups, 0.29 to 0.36 depending on the model. The differences between models (0.05) are much smaller."],
        ["What did you tune?", "The two tree models: 4 settings each, chosen by cross-validation inside 2015 to 2021. Linear regression has nothing to tune."],
        ["Why group the folds by company?", "Otherwise the same company sits in learning and checking, and the model recognises it instead of forecasting."],
    ], [0.34, 0.66], 8.6),
    KEEP, ("h2", "Where ESG pays (first: Fabian)"),
    ("tbl", [["Question", "Answer"],
        ["Is the Europe result real?", "It is the only cell of 14 that passes the Holm correction (p = 0.018). With the 4 years as the unit p is about 0.09. So: plausible, not proven, and an association, not a tradable return."],
        ["Latin America is -2.94. Isn't that as big?", "As long a bar, but its interval runs from -6.2 to +0.3, so it includes zero. Europe's runs from +1.2 to +5.0."],
        ["Why does the chart only show the years from 2021?", "Before 2021 no region is distinguishable from zero (Europe +0.47). The full table with both periods and the restated scores is in the memo and the notebook."],
        ["Does a good score cause higher returns?", "No. We compare firms with peers in the same industry and year; it is an association."],
        ["Is 2021 itself strong?", "No: year by year 2021 is +0.35; the effect shows in 2022 (+5.9), 2023 (+1.8) and 2024 (+4.2). The split at 2021 was set by the assignment."],
        ["results.json says 'premium', the slides say 'association'. Which is it?", "results.json uses the handout's word and gives the same caution in the same sentence: plausible, not proven, not shown to be tradable after costs."],
        ["Why are the restated estimates higher?", "What the revision added is related to later returns (rank correlation 0.16). That is what hindsight looks like in the data."],
    ], [0.34, 0.66], 8.6),
    KEEP, ("h2", "Backtest (first: Fabian)"),
    ("tbl", [["Question", "Answer"],
        ["Your rules beat the benchmark. Why no edge?", "The best rule's Sharpe difference is +0.11, but its 95% range is -0.16 to +0.38, so it includes zero. And 11% to 19% of random portfolios of the same size do as well."],
        ["So the ESG floor is free?", "It did not cost return here, but it cost concentration (19 instead of 94 names), volatility and trading. The gain is not from the floor: all high-score firms together earn about the benchmark, and most of the gain is one year, 2022."],
        ["Why start in 2018 and stop in 2024?", "The model needs earlier years to learn from (2015 to 2017). 2025 has only 6 months; with it every rule and the benchmark fall 1.6 to 2.3 points and the ranking stays."],
        ["Is the benchmark fair?", "It holds all firms equally, including firms that left, and pays no cost, as in the starter notebook. On survivors only it would be 0.46 points a year higher."],
        ["Are 20 basis points realistic?", "It is the convention set for the assignment. Higher costs would only lower the rules further, so the conclusion would not change."],
        ["Why not re-tune each year?", "The handout allows tuning once if we say so. Linear regression, our selected model, has nothing to tune; it only affects the gradient-boosting check."],
        ["Why not use the variant that did best?", "It was not the model chosen in step (b). Picking it now because it looks best would be choosing on the test period."],
        ["The memo says +0.05 for the 50th-percentile floor.", "Exactly it is +0.045 (0.464 minus 0.419); the memo rounded up. The conclusion is the same: the interval includes zero."],
    ], [0.34, 0.66], 8.6),
    KEEP, ("h2", "General (first: Laurin)"),
    ("tbl", [["Question", "Answer"],
        ["Who did what?", "Fabian led data, modelling and analysis; Laurin wrote the memo; Jan led the presentation. Each of us can explain every step."],
        ["What did you use AI for?", "AI tools were encouraged. We used an assistant to draft and review code and texts; every number was run and checked by us, and we take responsibility for the content."],
        ["How would this work with real data?", "We cover that in section 5 of our memo; in the talk we stay with the results on our data."],
        ["What would you do with more time?", "Test the Europe result on further years, try more model settings, and check whether any edge survives without its best single year."],
        ["What are you most sure of?", "That the data needed cleaning before any model: the leaking column alone would have produced a false forecasting edge."],
    ], [0.34, 0.66], 8.6),

    KEEP, ("h2", "If something goes wrong on the day"),
    ("tbl", [["Risk", "What we do"],
        ["We run over time", "Follow the rehearsal plan: shorten slides 4 and 5 (Fabian), never skip slide 7. Say only the headline of each card."],
        ["Laptop, file or projector problem", "Bring the PDF on a USB stick, in an email and on GitHub; know the talk without slides."],
        ["Someone is ill", "Everyone knows the whole script; whoever is there continues from the next slide."],
        ["A question about real data", "Say it is covered in section 5 of the memo and stay with our results (lecturer's rule)."],
        ["A question nobody can answer", "Say what we did measure and offer to check: \"We did not test that directly; what our results show is ...\"."],
        ["A number is challenged", "Name the notebook step (Part 2 lists them). Do not change a number on the spot."],
        ["A question on another member's part", "Answer it; the handout says everyone must be able to explain every step. Part 1 covers the minimum."],
    ], [0.30, 0.70], 8.6),
]
