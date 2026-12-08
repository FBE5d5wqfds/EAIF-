# Group 8: answers for the Q&A (prep for 8 December 2026)

Prepared 3 December 2026 for Fabian, as a companion to `Group_8_QA_questions_v2` (questions only). Numbering follows version 2;
section 10 answers the questions that only appear in version 1. Every number comes from the submitted notebook
(`submission/Group_8_notebook.ipynb`) unless it is marked **[post-check]**.

**[post-check]** = computed on 3 December with the notebook's own code and data, **not in the submission**. If you use one in the
Q&A, say so: *"We checked this after hand-in: ..."*. It is honest and it shows you went further. Never present it as a submitted result.

---

## 0. Analysis of the question list

### 0.1 How much time you really have

Earlier planning assumed 8 minutes of talk plus about 2 minutes of questions. The question list assumes 5 to 10 minutes. Plan for
**2 to 4 questions**. The top 12 in 0.3 matter far more than the long tail. A good answer is 2 to 3 sentences:
**number, then what it means, then the caveat.**

### 0.2 Answer pattern and two rules

- Start with the number, then say what it means for the investor, then give the limit. Example: *"+3.08 points per SD. A European firm 17
  points greener than its industry peers earned about 3 points more over the next year. But only in four years and one of 14 cells."*
- Questions on real data: the lecturer said the *talk* should not discuss it. In the Q&A, give a short answer from memo section 5
  (see 1.18) and do not open a long discussion.
- If you do not know: *"We did not test that directly; what our results show is ..."*. Never guess a number.

### 0.3 The 12 most likely questions

The lecturer wrote the data generator. He planted the problems and one relationship, so he will probe whether you *understood*
what you found, not only whether you found it. In order of likelihood:

1. Is Europe from 2021 the planted relationship? (1.9, 1.7, 1.8)
2. Negative R² / naive forecast wins (1.2, 1.3)
3. How did you detect Analyst_Outlook? (1.4)
4. Holm 0.018 vs Fama-MacBeth 0.09 (1.7)
5. Restated scores, and why +4.88 (1.11)
6. The bootstrap interval spans zero (1.12)
7. The 80th floor looks best, but "adds nothing" (1.13)
8. Why test error is much higher than CV error (1.17)
9. Survivorship (1.14)
10. Laurin or Jan: walk-forward and decision-time in the code (1.20, 9.2)
11. What +3.08 means in plain words (1.10)
12. Selection on CV vs the time-ordered check (6.2)

### 0.4 Questions with a wrong or loaded premise

Correct these politely if they come up. Each one is a chance to show you know your numbers.

| Question | What is wrong or missing | Correct answer |
|---|---|---|
| v1 3.53 "Why is past return sensible? What is momentum?" | The linear model's coefficient on past 12-month return is **negative** (-3.3 per SD) [post-check]. It learned reversal, not momentum, and mostly from year-level swings. | See 4.23 |
| v1 4.21 "number of trees, subsample" as tuned | Trees (RF 150, GB 100) and subsample (0.8) were **fixed**. Only RF depth/leaf and GB learning rate/depth were tuned. | See 4.16 |
| v2 4.18 "the tuned models are shallow" | Half true: RF chose depth **6** (the deeper option) but with 60-row leaves; GB chose learning rate 0.03, depth 3. | See 4.18 |
| v1 10.28 "Sharpe 0.457 vs 0.419: where does +0.11 come from?" | 0.457 - 0.419 = **+0.038** (no floor). +0.11 is the 80th floor: 0.533 - 0.419. | See 7, slide 6 |
| v2 5.3 / 5.4 "turnover 0.70 to 0.82", "benchmark 0.17" | Average turnover **includes the first year's full purchase (1.0)**. The benchmark's real yearly turnover is about 3% (entries and exits). | See 5.3, 5.4 |
| v2 2.2 "floor turns the portfolio into a sector bet" | In this data the E score is almost flat across industries (53.5 to 56.7) but varies across regions (45.5 to 62.1). The floor is a **region bet (Europe)**, not a sector bet [post-check]. | See 2.2 |
| v2 6.7 Q17 "benchmark 4.62% vs 8.77%" | Different windows: 2015 to 2025 (126 months, includes the weak half year 2025) vs 2018 to 2024 (84 months). | See 6.17 |

### 0.5 What the post-checks found (all support your story)

| Check | Result | Answers |
|---|---|---|
| Europe from 2021 + log market value control | +3.06 (se 0.96, p 0.0014); E score uncorrelated with size (-0.01) | 1.8, 2.3, 3.5 |
| + missing-data flag / disclosers only | +3.02 / +3.33 (p 0.0019 / 0.0014) | 2.9 |
| Europe vs other regions, from 2021 (interaction) | Europe slope higher by **+3.75** (se 1.02, p 0.0002); other regions -0.24 | 3.16 |
| Leave one industry out (Europe 2021) | 2.62 to 3.43: no single industry drives it | v1 5.30 |
| Winsorised returns (1%/99%) | +3.10 (p 0.0011) | 4.3 |
| Change in E score (instead of level) | No relation: Europe from 2021 +1.60 (p 0.11); all regions +0.50 (p 0.28) | 2.7 |
| Exits vs E score | Mid-year exit share by E tercile 3.2% / 2.7% / 3.7%: no pattern | 3.7 |
| Last-month return of exiting firms | Mean +0.70% vs +0.78% all months: no delisting loss in the data | 6.14 |
| ESG features in the forecast | Linear CV RMSE 28.876 with them, 28.865 without: they add nothing | 4.27 |
| Leak scan of all 16 numeric features | Within-year rank correlation with next return at most 0.035 in absolute value (Analyst_Outlook 0.68) | 4.15 |
| Alpha (80th floor minus benchmark, on market and size factors) | 2.7% a year, t = 1.16: not significant | 3.25 |
| Max drawdown | No floor -32.4%, 80th floor -30.2%, benchmark -28.6% | 5.11 |
| Information ratio | No floor 0.12 (tracking error 4.4%), 80th floor 0.42 (6.3%) | 5.11 |
| 80th floor region mix | 42% Europe in the picks vs 21% in the benchmark | 5.10 |
| 2022 holding year (80th floor) | 10 of 18 picks in Manufacturing, which returned 35.3% that year vs about 22% overall | 5.7, 5.10 |
| Europe-only E tilt, top vs bottom quintile | 2021 to 2024: +7.7 points a year (t 2.86); 2018 to 2024: +3.6 (t 1.77). In-sample, chosen after looking | 5.12, 5.13 |
| Benchmark with 20 bp costs | 8.70% (was 8.77%), Sharpe 0.415 | 5.4 |
| 9,002 to 9,182 is +180, not +181 | 181 firm-years went 13 to 12 months; 1 went 12 to 11 (an exiting firm whose duplicate month looked like a full year) | 6.19 |

---

## E. The Environmental score, explained

The numbers in this section marked **[post-check]** were computed on 8 December 2026 from the data files (unit error fixed),
not in the notebook. They describe the score; they do not change any result.

### E.1 In one sentence (for the talk)

*"The Environmental score is a rating from 0 to 100, published once a year with the annual report, that says how well a firm
manages its environmental footprint. In our data it tracks closely how much carbon, water and energy a firm uses per dollar of sales
compared with firms in the same industry."*

### E.2 What an Environmental score is in general

- **A product, not a measurement.** A rating provider (in real life: MSCI, Sustainalytics, LSEG and others) collects data on a firm
  and turns it into one number with its own method. Each provider chooses what to include and how to weight it.
- **Typical inputs:** environmental performance (emissions, water, energy, waste), policies and targets, how much the firm discloses,
  and its exposure to environmental risk (for example a utility running coal plants).
- **The E in ESG.** The overall ESG score combines E (Environmental), S (Social: employees, customers, supply chain) and
  G (Governance: board, shareholder rights, accounting).
- **Relative or absolute.** Many providers score a firm *against its industry peers* (best-in-class). An oil firm can then score
  high if it is cleaner than other oil firms. Others score absolute risk exposure.
- **Why investors care.** Two stories. (1) Risk: firms with a poor environmental record face carbon taxes, regulation and lawsuits.
  (2) Demand: if many investors want green shares, their prices rise. If prices do not yet reflect the score, greener firms could
  earn more; if they do, nothing extra is left to earn.
- **Three weaknesses.** Providers disagree (six major raters correlate only 0.38 to 0.71). Scores partly reward *reporting* rather
  than behaviour. And providers revise past scores (restatement).

### E.3 What the score looks like in our data

The data dictionary only says "0 to 100", with no method. So we describe how it behaves **[post-check]** unless noted.

| Property | What the data show | What it means |
|---|---|---|
| Scale | 0 to 100; mean 55.3, median 55.2; half of all scores lie between 43.7 and 67.1 | A "typical" firm scores about 55 |
| Spread within a year | Standard deviation about 17 points in every year (16.5 to 17.8) | Our unit "1 SD" is about 17 points |
| Trend over time | The average rises from 51.4 (2012) to 59.3 (2025), about 0.6 points a year | A 60 in 2013 was above average; in 2025 it is about average. That is why we standardise within year |
| What drives it | Within the same industry and year, it correlates **-0.89** with log carbon per revenue (water and energy: also -0.89) | Higher score = smaller environmental footprint per dollar of sales than peers. Here the score really measures performance |
| Industry vs region | Almost the same average in every industry (53.5 Retail to 56.7 Energy), but very different by region (45.5 Middle East to 62.1 Europe) | It behaves like an industry-relative score. Region matters a lot: Europe is the greenest region |
| Link to the other scores | Correlation with Social 0.07 and with Governance 0.10. ESG_Score ≈ 0.37 E + 0.34 S + 0.28 G (fits 94%) | E is its own dimension, about one third of the overall ESG score |
| Link to the business | No relation to profit margin (0.01), growth (-0.01) or size (0.00) | A green firm is not simply a big or profitable firm, so these cannot explain our Europe result |
| Persistence | Year-to-year correlation 0.93; a typical yearly change is 4 to 5 points; only 12% of changes exceed 10 points; 85% of all variation is between firms | The score is mostly a stable firm trait, not news. The *change* in the score had no link to returns (see 2.7) |
| Missing data (notebook) | Carbon, water and energy are missing in 13.2% of rows; mean score 47.2 where missing vs 56.5 where reported. Missing in 22.6% of the lowest-scoring fifth vs 5.6% of the highest **[post-check]** | Firms that do not disclose get lower scores, so disclosure is rewarded |
| Limits (notebook) | 65 scores at exactly 0 or 100 (7 at 0, 58 at 100) | The scale is capped; differences at the very top are lost |
| Restated version (notebook) | 35% of the rows were later changed, by 5.7 points on average among those changed; still 0.98 correlated with the original | Small changes, but linked to later returns: hindsight |

### E.4 How we used it, step by step

1. **Which score.** The point-in-time score of fiscal year Y, as first published (between 31 March and 31 May of Y+1). It is known on
   1 July of Y+1, when the investor decides. We never used the restated score for decisions.
2. **Standardise within year.** Score minus that year's average, divided by that year's standard deviation (about 17). A
   standardised score of +1 means "17 points above the average firm of that year". This removes the upward drift.
3. **Compare with peers.** Each firm is compared only with firms of the same industry in the same year (industry-by-year effects),
   region by region. So a European Utility is compared with other European Utilities of the same year.
4. **Link to returns.** We regressed the next 12-month excess return (July Y+1 to June Y+2) on the standardised score. The slope is
   the extra return per 17 points of score.
5. **Restated comparison.** The same with the restated score, to show what hindsight does (+4.88 instead of +3.08 in Europe).
6. **The floor in the backtest.** Before ranking on the forecast, we removed firms below the 50th or the 80th percentile of that
   year's score. The 50th percentile is about 54 to 58 points; the 80th about 69 to 72 **[post-check]**. Because Europe is the
   greenest region, 32% of European firm-years pass the 80th floor vs 20% overall, so the floor tilts the portfolio towards Europe.

### E.5 Reading +3.08, with an example

Take two European firms in the same industry, say Manufacturing, at formation on 1 July 2022 (fiscal year 2021: average score 57.1,
standard deviation 17.1).

- Firm A has an Environmental score of 74: one standard deviation above average.
- Firm B has 57: exactly average.

Our estimate says firm A earned **on average about 3.08 percentage points more excess return** from July 2022 to June 2023 than firm
B. If European Manufacturing firms earned 20% that year, A-type firms earned about 23%, B-type about 20%.

Three caveats in the same breath:

- **An average over many firms.** Single firms' returns miss by about 30 points a year, so a 3-point tilt only shows across many firms.
- **Uncertain.** The 95% interval is 1.2 to 5.0 points, and with the four years as the unit p is 0.09: plausible, not proven.
- **An association.** It shows that greener firms earned more; it does not show that being greener *caused* it.

### E.6 What the score is not

- **Not a return forecast on its own.** Pooled over all regions it has no link to later returns (-0.12 before 2021, +0.63 from 2021,
  both zero). Only Europe from 2021 stands out.
- **Not comparable across providers.** Another provider might rank the same firms differently.
- **Not size or profitability in disguise.** It is unrelated to both in this data, and the Europe result stays at +3.06 with a size
  control **[post-check]**.
- **Not the same in every region.** Europe averages 62 and the Middle East 46. That is why we compare firms within their region and
  industry, never across.

### E.7 Questions about the score you may get

**E.7.1 What does the Environmental score actually measure?** In our data, mainly the environmental footprint relative to industry peers:
within the same industry and year, it moves almost one-for-one (-0.89) with carbon, water and energy per dollar of sales. It is also
lower for firms that do not disclose those figures.

**E.7.2 Why standardise it?** The average rises by about 0.6 points a year, so a raw 60 means different things in 2013 and 2025.
Standardising within year compares each firm with the firms of the same year, in a unit that is the same every year (about 17 points).

**E.7.3 Why "per standard deviation" and not "per point"?** Because it makes the effect easy to read: one SD is the step from an average
firm to a clearly green one. Per point it would be 3.08 / 17 ≈ 0.18 percentage points.

**E.7.4 Is a high score just a European effect?** Partly in levels: Europe is the greenest region (62.1 on average). But our estimate
compares European firms only with other European firms of the same industry and year. The +3.08 is about *greener than European
peers*, not about being European.

**E.7.5 Could a firm game its score?** In real life, yes, partly by reporting more (greenwashing). In our data the non-disclosers
score lower, which hints at that. But the strong link to actual carbon intensity (-0.89) shows the score is mostly driven by
real performance here.

**E.7.6 Why did you use E and not the overall ESG score?** The handout prescribes E for task (c). It is also the most concrete pillar:
it is tied to measurable quantities (carbon, water, energy). E, S and G are almost unrelated (correlations 0.07 to 0.10), so the
overall score would mix three different things.

### E.8 Words to use and to avoid

| Say | Avoid |
|---|---|
| "is associated with", "went with" | "causes", "drives" |
| "about 17 points above its peers" | "a good company", "a sustainable company" |
| "the score as first published (point-in-time)" | "the ESG data" (which version?) |
| "plausible, not proven", "in one of 14 groups" | "ESG pays", "green firms outperform" |
| "the provider's score in this dataset" | "the firm's true environmental quality" |

---

## 1. The 20 questions to drill first

**1.1 One sentence: your answer to the committee, and the biggest caveat?**
Say: *"Do not allocate capital to an ESG-score or model-based rule on this evidence: no model beat a naive forecast, and the backtest edge
cannot be told apart from luck. The biggest caveat is Europe from 2021, the one place the Environmental score went with higher returns.
It is plausible, but it rests on four years, so we would revisit it if it holds out of sample."*

**1.2 Test R² of -0.52: what does a negative R² mean, and is the model useless?**
Say: *"R² compares our forecast with the test years' own average, +21.6%. Every forecast sits near the training average of +0.9%, so
everything looks bad on that scale. Even the naive forecast scores -0.45. Against the fair benchmark, the training mean, our model's
out-of-sample R² is -0.05: slightly worse than doing nothing. So yes, on this data the model has no skill out of sample."*
Why: R² = 1 - SSE/SST, and SST uses the test mean. The naive forecast's -0.45 is almost exactly its bias squared over the
variance: (21.6 - 0.9)² / 30.9² ≈ 0.45. The negative R² is mostly a level shift, not a bug. The starter notebook already got -0.48.

**1.3 Linear loses to naive on the test (38.10 vs 37.20), yet you selected it. Why, and was the rule right?**
Say: *"The handout prescribes: select on cross-validation inside the training years, report the test once. On CV, linear won, but the three
models were within 0.05 points, a tie. Choosing on the test years would have flattered the winner. Gradient boosting had the lowest test
error, 37.84, and we deliberately did not switch. The rule was right; the outcome is that no model has skill, which the handout calls a
legitimate result."*

**1.4 How did you find that Analyst_Outlook carries future information? Why not a skilled analyst?**
Say: *"We correlated it with returns in three 12-month windows. With the 12 months after formation the rank correlation is 0.68; with the
two windows before it is -0.01 and 0.01. A real analyst would show some link to past returns, and no analyst forecasts one-year
returns with 0.68: our best model reaches about 0. With it, a random forest's test error falls from 37.6 to 29.1, far below the
baseline. So the column behaves as if stamped with next year's return. We say 'behaves as if' because we cannot see how it was made."*

**1.5 Two of your seven problems: how detected? How do you know the audit is complete?**
- Unit error: carbon, water and energy grow with sales within an industry. We fitted that relation on normal firms. 28 firms sat about
  3 log10 units (factor 1,000) below it in most years. A size cut-off (sales above 100,000) would flag 36 firms, but 8 of them are
  genuinely large with normal carbon per sales, so we kept 28.
- Duplicates: a key check on (Company_ID, Month) found 300 pairs. They are not exact duplicates (they differ by up to 0.01 points),
  which is why a plain `drop_duplicates()` would miss them.

Complete? Say: *"We cannot prove completeness. We followed a checklist on all five files: duplicate keys, units, missing values and
for whom, timing (publication dates, leakage), and sample selection (survivors). The structure checks found nothing else: no duplicate
firm-years, no firm changing industry or region, every row published 31 March to 31 May, no gaps in return histories."*

**1.6 Name the six new features and justify one with the decision-time rule.**
Change in Environmental score (ESG momentum), change in profit margin, log market value to revenue (valuation), log carbon intensity
(carbon per revenue, gaps filled with the industry-year median), a 'carbon missing' flag, and the volatility of the 12 monthly
returns before 1 July.
Example: *"Past volatility uses the monthly returns from July of the previous year to 30 June. All are known on 1 July. Env_Change is
this year's point-in-time score minus last year's, both from reports published by 31 May."* The code also asserts that every row's
publication date is before 1 July of the formation year.

**1.7 Europe from 2021: raw p 0.0013, Holm 0.018, but p 0.09 with years as the unit. Which do you believe, and why so different?**
Say: *"They answer different questions. Firm-clustered errors treat the 223 firms as the independent evidence: is the link stable
across firms? The Fama-MacBeth test treats the four years as the evidence: is it stable across time? With four years, the yearly
slopes are +0.35, +5.93, +1.81, +4.18, so the t-statistic is 2.48 with 3 degrees of freedom, and you would need 3.18 for 5%. For an
investor, time is the risk, so we believe the cautious reading: plausible, not proven."*
Why: firm-clustered t = 3.08 / 0.96 ≈ 3.2. Clustering by firm assumes the years are independent, but all firms in a year share
that year's shock. Four years cannot be clustered reliably, so Fama-MacBeth is the practical check.

**1.8 One of 14 cells: not luck? Causal? Confounded by size?**
Say: *"Not luck alone: it is the only cell that survives the Holm correction for 14 tests. Not causal: we compare firms with industry
peers in the same year, which is an association, rung one of the causality ladder. On size:"* **[post-check]** *"we added log market
value after hand-in and the estimate stays at +3.06; the E score is not correlated with size in this data (-0.01). Adding the
missing-data flag and valuation gives +3.01."* Other possible confounders: profitability or region-specific sector shocks that are not
in our controls.

**1.9 The generator planted one genuine relationship. Did you find it, and only it?**
Say: *"We think so, but we hold it with caution. Europe from 2021 is the only cell that passes Holm; Europe before 2021 is +0.47 and
zero; pooled over all regions there is nothing. Only it: every other cell's interval includes zero. The restated scores make more cells
look significant, Europe before 2021 and Asia from 2021, but those disappear with point-in-time scores, which is the trap."*
**[post-check]** *"After hand-in we also tested Europe against the other regions directly: the difference is +3.75, p = 0.0002, and no
single industry drives it."* Do not claim certainty. "Plausible, not proven" is your graded honesty (4 of 15 points).

**1.10 What does "+3.08 points per standard deviation" mean for an investor?**
Say: *"Take two European firms in the same industry and year. If one has an Environmental score about 17 points higher (one standard
deviation), it earned on average about 3 percentage points more excess return over the next 12 months. The mean excess return in
the sample is about 7%, so that is sizeable, but it is an average association, not a guaranteed spread you can trade."*
Translation **[post-check]**: the top and bottom E quintiles are about 2.8 SD apart, so in theory about 8.6 points. The Europe-only
top-minus-bottom quintile in 2021 to 2024 earned +7.7 points a year, consistent with that, but in-sample.

**1.11 Why are restated scores dangerous, and why does the effect grow to +4.88?**
Say: *"Restated scores are the history as it looks today. The provider revised past scores later. What the revision added correlates
0.16 with the returns that followed: in a joint regression, +5.3 points per SD of the revision. A revision cannot know future returns
unless it was made after them, so the restated history carries hindsight. It inflates every cell by 0.9 to 2.5 points. On 1 July an
investor had only the original score, so a backtest on restated scores promises returns nobody could earn."*

**1.12 Sharpe difference interval -0.16 to +0.38: how computed, what does it say?**
Say: *"We took the 84 monthly returns of the best rule and the benchmark, drew 84 months with replacement 5,000 times, using the
same months for both, and recomputed the Sharpe difference each time. The middle 95% runs from -0.16 to +0.38. It includes zero, so
the +0.11 advantage cannot be told apart from noise."*
Why the same months: rule and benchmark move together with the market. Drawing the same months keeps that link, so the interval
measures the uncertainty of the *difference*, not twice the market's noise.

**1.13 The 80th floor had the highest return. Why do you say the floor added nothing?**
Say: *"Because holding all firms above the 80th percentile at equal weight earns 8.9% a year, the same as the benchmark's 8.8%. So
the high-score universe itself is not better. The rule's 11.4% comes from the about 19 names the model picked, mostly in one year:
formation year 2022, +45% against +22%. Without 2022, every rule trails the benchmark. And 11% of random 19-name portfolios from the
same pool did at least as well."*

**1.14 What is survivorship bias here, and how much did it move the benchmark?**
Say: *"The current-universe file lists only the 987 firms alive today; 389 of 1,376 left. Testing on survivors hides the firms that
failed. The equal-weight benchmark earns 4.62% a year on the full panel vs 5.18% on survivors (2015 to 2025); in the backtest window,
8.77% vs 9.22%, so +0.46 points a year of pure illusion. That is about the size of the no-floor rule's whole advantage (+0.62)."*
The last sentence is the punch line: survivorship alone could create a fake edge of the size we observed.

**1.15 Why split by formation year and group CV by company, not a random split as in class?**
Say: *"A random split puts a firm's 2019 row in training and its 2020 row in the test. Firms are persistent, so the model would
recognise firms instead of forecasting, and future years would help predict past ones. Splitting by time mimics the investor, who only
has the past. Inside training, grouping by company keeps all years of one firm in the same fold for the same reason."*

**1.16 Walk through the timeline. What does an investor know on 1 July?**
Fiscal year Y closes; the report is published between 31 March and 31 May of Y+1 (checked: every row). On 1 July of Y+1 (the formation
year) the investor has that report and monthly returns up to 30 June. The portfolio is held July Y+1 to June Y+2; that 12-month
return is the target. In code: `Formation_Year = Year + 1`, and an `assert` stops the notebook if any row's publication date is not
before 1 July. Past returns use only July Y to June Y+1. In the backtest, the model for formation year Y is trained only on formation
years up to Y-1, whose holding periods end by 30 June of Y.

**1.17 Why is the test error (37 to 38) so much larger than the CV error (about 29)?**
Say: *"Mainly a level shift: the test years averaged +21.6% against +0.9% in training. A naive forecast that knew each test year's mean
would score 30.9. The rest is a lack of skill: after removing each year's mean, the models still lose to a zero forecast (31.2 to 31.4
vs 30.9). And CV mixes years, so it cannot see a shift between periods; it is optimistic."*

**1.18 ESG ratings correlate only 0.38 to 0.71 across providers. What does that break, and what survives with real data?**
Say: *"Our Europe result rests on one provider's score. With six providers that disagree that much, a premium found on one score may
not exist on another, so the Europe result does not survive as an investment case until it holds on other providers and new years.
What survives: no model beating a simple average (one-year returns are hard to forecast), and the need to audit data first. The
'floor costs nothing' finding does not survive: real high-score firms cluster in sectors, so a floor becomes a sector bet."*
(Memo section 5 table. Keep it short; see 0.2.)

**1.19 The floor cost no return. Evidence against the strategy, or just not for it? A client who wants an ESG mandate anyway?**
Say: *"Not for it. We found no evidence that the floor earns extra, and also no evidence it costs return in this sample. Its costs were
concentration (19 instead of 94 names), slightly higher volatility and more trading. For a client who wants ESG for values, our answer
is: you can, but do not expect a premium, and use a milder filter, for example best-in-class within each industry and region, to stay
diversified."*

**1.20 Laurin or Jan: how does the walk-forward avoid look-ahead, in the code? How did you check the AI-written code?**
Code (cell (d) Step 1): `for y in 2018..2024: train = rows with Formation_Year <= y-1 and 12 full months; fit; predict formation year y`.
An `assert` checks that the training data never contains year y. The scaler is inside the pipeline, so it is refitted each year too.
AI check ✎ (fill in your own words): we ran the notebook top to bottom in a fresh Colab session several times and compared every
number with a local run; we checked key numbers by hand (for example the naive forecast, the 1,000 factor, the Holm adjustment
0.0013 × 14 = 0.018); there are asserts for the decision-time rule; and the group reviewed each result sheet before writing.

---

## 2. Perspective A: ESG data and ratings

**2.1 What is an Environmental score conceptually?** In practice a mix: disclosed policies, reported performance (emissions,
water, energy), and exposure to environmental risk, weighted by the provider's own method. In our data we cannot see the method; we
only see that it is lower where the environmental figures are missing (47.2 vs 56.5), which hints that disclosure is rewarded.

**2.2 Industry-relative or absolute? Does the floor become a sector bet?** **[post-check]** Mean E by industry is almost flat (53.5
Retail to 56.7 Energy), so it behaves like an industry-neutral score. By region it is not: 45.5 (Middle East) to 62.1 (Europe). So
the floor is a region bet: Europe makes up 33% of the above-80th pool and 42% of the 80th floor's picks, vs 21% of the benchmark. Our
task (c) regressions are unaffected, because they compare firms within industry and year, region by region.

**2.3 Is E related to firm size?** **[post-check]** No: correlation with log market value -0.01 overall, +0.01 in Europe from 2021.
Controlling for size leaves Europe at +3.06. In real data, large firms disclose more and score higher, so this would matter.

**2.4 Why E and not S or G?** The handout prescribes the Environmental score for task (c). Materiality: E matters most in Energy,
Utilities, Manufacturing and Transportation; S in Healthcare and Retail; G everywhere, especially Finance.

**2.5 Score drift by region and year: improvement or inflation?** From scores alone you cannot tell. Standardising within year removes
any common drift, so we compare firms against the same year's distribution. Region-specific drift is handled because each region
is its own regression with industry-by-year peers.

**2.6 213 rows at exactly 0 or 100: what does censoring say?** The provider clips its scale. Firms beyond the bounds get the same score,
so the ranking loses resolution at the extremes. It is 1.5% of rows; removing the 94 affected training rows moves the linear test error
from 38.10 to 38.00, so it changes nothing.

**2.7 Does the change in E relate to returns?** **[post-check]** No. Standardised change in E, same set-up: all regions +0.21 (before
2021) and +0.50 (from 2021), Europe from 2021 +1.60 (p 0.11). With level and change together in Europe from 2021, the level stays
+2.73 and the change is +1.12 (p 0.28). The signal is in the level.

**2.8 Missing in 13.2% of rows, lower E where missing. What does that suggest about the provider?** Missing is not random: by region
6.3% in Europe vs 13.0% to 18.9% elsewhere, and lower scores where missing. It looks as if the provider scores non-disclosers lower, so
the score partly measures disclosure.

**2.9 Within Europe from 2021, does the slope survive without filled values, or with the missing flag?** **[post-check]** Yes. With the
flag +3.02 (p 0.0019); disclosers only +3.33 (p 0.0014, 765 firm-years). Europe has few gaps anyway (6.3%), so gaps cannot drive it.

**2.10 Doesn't the median fill make a non-discloser look average?** Yes, that is the weakness of any fill, which is why we add the
missing flag: the model can then treat non-disclosers separately. A more conservative alternative is to fill with a high quantile
(assume the worst), as many real investors do. It barely matters here: dropping the carbon features moves the test error 38.10 to 38.05.

**2.11 What is a restatement, and why do providers restate?** A revision of past scores: new methodology applied backwards, corrected
data, late disclosures. Providers do it to keep history consistent with today's method; the problem is that today's method may use
information that was not available back then.

**2.12 How did you show hindsight? Proven or inferred?** Inferred. What the revision added correlates 0.16 with later returns (within
year); in a joint regression the revision part is +5.26 per SD (se 0.21) while the original score is +0.71. A revision made in real
time cannot know later returns. Proof would need revision dates, which the file does not have.

**2.13 459 firms all changed (mean 5.7 points), yet 86% of top-decile names stay. Small or large?** Small for a portfolio list, large
for inference: it adds 0.9 to 2.5 points to every estimate and, before the Holm correction, makes Europe before 2021 and Asia from
2021 look significant. Small changes, systematically linked to the outcome, are exactly how hindsight looks.

**2.14 A manager who backtested on restated data: what would they have told clients?** That ESG pays globally: with restated scores,
all regions pooled show +0.87 (before 2021) and +2.13 (from 2021), both significant before correction, and Europe +4.88. With
point-in-time scores the pooled effect is -0.12 and +0.63, both zero. They would have sold a global premium that does not exist.

**2.15 With a second provider, how would you use it?** Re-run the Europe test on each provider; trust only what holds on both. Or use
the average, or restrict to firms where providers agree. Using one rating as an instrument for the other corrects for measurement error
(Berg, Kölbel and Rigobon use this idea).

**2.16 Would Europe hold with another provider?** Probably weaker. Disagreement is measurement noise, which pulls estimates towards
zero, and the effect may be specific to how this provider scores. That is why the memo says it does not survive as an investment case yet.

**2.17 Greenwashing: could a high E reflect good reporting rather than good behaviour?** Yes. Scores reward disclosure and policies,
and our missing-data pattern hints at that. A firm can raise its score by reporting more without emitting less.

**2.18 What could a 2021 break stand for in real markets? How would you test SFDR?** (Keep short; the data are simulated.) SFDR applied
from 10 March 2021 and pushed EU funds to label and buy greener firms. Test: compare EU with non-EU firms before and after (difference
in differences), and check whether the effect is larger in firms with high ownership by SFDR Article 8 or 9 funds.

**2.19 (stretch) Inflows: higher realised returns, then lower expected returns?** Yes. Buying pressure raises prices now (high
realised returns) and lowers future expected returns (Pástor, Stambaugh and Taylor, "Dissecting green returns", 2022). A realised
premium is not an expected premium; it may be a one-off repricing.

**2.20 (stretch) Point-in-time data and carbon scopes?** Use the provider's point-in-time history (as first published) or archive
snapshots yourself. Scope 1: direct emissions; scope 2: purchased energy; scope 3: the value chain (largest, least reliable).

---

## 3. Perspective B: asset-pricing econometrics

**3.1 Write down the regression for one cell.**
Excess return(i, t+1) = β × standardised E(i, t) + industry-by-year effect + error, run separately per region and period, errors
clustered by company. The fixed effects absorb everything common to one industry in one year: its return that year, its average score.

**3.2 Excess return in (c), total in (b)?** Set by the handout and confirmed in the coaching. With industry-by-year effects the
risk-free rate is the same for all firms in a year, so it barely changes the slope.

**3.3 What do industry-by-year effects remove, and not remove?** They remove sector booms and sector-wide score levels in a given year.
Because each regression is one region, they are effectively region-by-industry-by-year. They do not remove firm characteristics
such as size, valuation or past return (see 3.5).

**3.4 Why standardise within year across all firms, not within region? (trick)** Within one region's regression, standardising across all
firms is just a linear rescaling of the raw score. The mean shift is absorbed by the fixed effects, and the scale only changes the unit
("per SD"). Standardising within region would change the size of the coefficient but **not its t-statistic or p-value**. Across all firms
keeps one common unit (about 17 points) for every region, so cells are comparable. Coaching confirmed this choice.

**3.5 Does Europe survive a size control?** **[post-check]** Yes: +3.06 (se 0.96, p 0.0014). This is the course's own confounder
example (Week 2: firm size drives both ESG reporting and valuation). Here it does not bite, because E is unrelated to size in this data.

**3.6 Why not other characteristics as controls?** The question is whether the score, compared with peers, goes with higher returns.
Controls that are themselves return predictors can absorb part of the channel. As a robustness check **[post-check]**, size, missing
flag and valuation together leave +3.01.

**3.7 Task (c) keeps only firm-years with 12 months. If low-E firms exit more, is that biased?** **[post-check]** They do not: mid-year
exit share by E tercile (low to high) 3.2%, 2.7%, 3.7%; in Europe 4.0%, 2.9%, 3.8%. No pattern, so no bias here.

**3.8 What does clustering by company do?** The same firm appears up to 12 times; its errors are related. Clustering counts a firm's
years as related evidence, so standard errors are not overstated. It extends the robust errors from class.

**3.9 Fama-MacBeth in two sentences.** Estimate the slope separately in each year, then test whether the average of the yearly slopes
differs from zero, using their spread across years. With four slopes (+0.35, +5.93, +1.81, +4.18) the mean is +3.07, t = 2.48, 3 degrees
of freedom, p = 0.09.

**3.10 t ≈ 3.2 vs 2.5: which matters for an investor?** The years. An investor earns a premium year after year; the danger is that it was
a few lucky years. Four years cannot rule that out.

**3.11 (stretch) Cluster by year too?** In principle yes (all firms share each year's shock), but with four clusters the estimate is
unreliable; you need many clusters. Fama-MacBeth is the practical substitute.

**3.12 Holm vs Bonferroni.** Bonferroni multiplies every p-value by the number of tests (14). Holm sorts them: the smallest is
multiplied by 14, the next by 13, and so on, stopping at the first that fails. It controls the same error (any false positive) but is
less strict for the later ones. For the smallest p both give 0.0013 × 14 = 0.018.

**3.13 Why 14 tests? You ran more.** The 14 region-period cells are the family the handout defines; the rest are robustness checks on
the same question. Even if you counted about 30 tests, Bonferroni would give 0.0013 × 30 = 0.039, still below 0.05.

**3.14 Why might the brief split at 2021?** It is the designer's choice. Plausible stories: post-COVID, SFDR from March 2021, and the
EU taxonomy. In our data the change shows from 2022 on.

**3.15 Interaction test (+2.61, p 0.038) run after singling out the cell: why weaker?** Because we chose to test Europe after seeing it
stand out. The p-value assumes the test was planned. We labelled it exploratory.

**3.16 Did you test Europe against the other regions?** In the submission, no. **[post-check]** Yes now: from 2021, Europe's slope is
+3.75 higher than the other regions' (se 1.02, p 0.0002); with region-by-industry-by-year effects +3.45 (p 0.002). The point behind the
question is correct: "significant here, not there" is not itself a test (Gelman and Stern 2006).

**3.17 Latin America -2.94 (raw p 0.077): why not a discount?** Its interval runs from -6.19 to +0.31 and crosses zero, its
Holm-adjusted p is 0.995, and it is a small cell (390 firm-years, 107 firms), hence the wide error (1.66). Europe's interval stays above
zero.

**3.18 Yearly slopes +0.35, +5.93, +1.81, +4.18: does it start in 2021 or 2022?** In 2022. The 2021 slope is essentially zero. The
"from 2021" label is the handout's split.

**3.19 In real time, would you have tilted to Europe by July 2022?** No. On 1 July 2022 only formation year 2021 had finished (+0.35),
and earlier European slopes were mixed (2018 -2.97, 2019 -1.32, 2020 +1.70). By July 2023 you would have seen +0.35 and +5.93: still
one good year. A real-time investor would have caught at most 2023 and 2024.

**3.20 Sharpe ratio, and why √12?** Mean monthly excess return divided by its standard deviation, times √12. The mean scales with 12
months, the standard deviation with √12 (if months are independent), so the ratio scales with √12.

**3.21 Why the same months for rule and benchmark?** Both move with the market. With the same months the bootstrap keeps that link and
measures the noise of the difference. Independent draws would add the market noise twice and make the interval much too wide.

**3.22 Why does the block bootstrap not widen the interval?** Blocks keep runs of neighbouring months together. If the monthly
differences were positively autocorrelated, blocks would widen the interval; they narrow it (12-month blocks: -0.07 to +0.31). So the
differences are not positively autocorrelated, and resampling single months was, if anything, conservative.

**3.23 Slide 6 shows only the best rule's interval, chosen afterwards.** Picking the best of three makes it look better than it is. A
correction: in each bootstrap draw take the maximum difference over the three rules. It does not matter here: even the flattering
interval includes zero.

**3.24 What does the random-portfolio check show that the bootstrap does not?** The bootstrap asks whether the observed series could
be noise over time. Random portfolios ask whether the stock picking beats luck: 1,000 draws of the same number of names from the same
pool and the same cost rules. 11% to 19% did at least as well, so the picks are within what luck produces.

**3.25 Regress rule-minus-benchmark on the market and size factors: any alpha?** **[post-check]** 80th floor: alpha 0.22% a month
(about 2.7% a year), t = 1.16, not significant; size beta -0.14 (tilts towards larger firms). No floor: 0.9% a year, t = 0.59.

**3.26 (stretch) Why bootstrap rather than an analytical test?** The handout asks for a bootstrap. Analytical tests (Jobson-Korkie,
Ledoit-Wolf) need assumptions on the return distribution. The bootstrap needs fewer and handles fat tails.

---

## 4. Perspective C: machine learning and forecasting

**4.1 Total return mixes timing with selection. Should the target be excess over the year mean, or a rank?** For a ranking rule, yes,
a cross-sectional target would be cleaner; the handout prescribes total return. We checked it as a diagnostic: after removing each test
year's mean, the models still lose to a zero forecast (31.23 to 31.40 vs 30.91). So the conclusion holds for the cross-sectional part.

**4.2 Why RMSE and not rank correlation?** RMSE is the handout's metric. We also report the rank correlation because the backtest only
needs the order: about -0.02 on the test years, +0.01 over 2018 to 2024. Both say no skill.

**4.3 Fat tails, eight -95% months: winsorise the target, or use MAE?** We did not. RMSE is sensitive to outliers, but the rank
correlation is not, and it also shows no skill, so outliers are not hiding skill. **[post-check]** In task (c), winsorising the outcome
at 1% and 99% leaves Europe at +3.10.

**4.4 Against which mean is R² -0.52 computed?** The test years' own mean (+21.6%), as `r2_score` does. Against the training mean the
out-of-sample R² is -0.05 (linear), -0.04 (RF), -0.03 (GB): 1 - (38.10/37.20)².

**4.5 Why group CV by company?** Firms are persistent (size, industry, level of returns). Without grouping, a firm's other years sit in
training and the model recognises the firm instead of forecasting.

**4.6 Folds mix years: why is CV optimistic?** All firms in a year share one market shock. With years mixed, a model can learn the
2018 boom from other 2018 rows and use it on the 2018 rows in the validation fold. On the true future that information does not
exist. Our time-ordered check confirms it: validated in time order, the naive forecast wins (30.46 vs 30.63 to 30.77).

**4.7 Fixed folds; GroupKFold's assignment flipped the near-tie. What does that say about selection?** That the selection is fragile: a
tie. We fixed folds (company rank modulo 5) so the result is the same on every computer and scikit-learn version. It does not change
the conclusion, because no model beats the naive forecast.

**4.8 Three test years, rank correlations +0.07, -0.05, -0.09: can any conclusion be more than anecdotal?** "Skill" could not be
established on three years. "No skill" is supported by more: the time-ordered validation on 2017 to 2021 points the same way, so
eight years in total.

**4.9 Scaler inside the pipeline: why does it matter?** The means and SDs are learned only from the training fold, so the validation fold
leaks nothing into the scaling. Small in practice, but correct.

**4.10 Does standardising change OLS predictions? If not, why do it?** It does not: OLS is invariant to rescaling. We do it because the
handout asks, because coefficients become comparable (points per SD), and because it would matter for regularised models.

**4.11 (stretch) Why not nested CV?** Nested CV would give an unbiased estimate of the tuned model's error. We use the test set for
that instead; CV is only for choosing, and the grid is tiny (four settings).

**4.12 Define leakage; the three forms you checked.** Leakage: using information not available at decision time. (1) A leaking column:
Analyst_Outlook. (2) Restated values: scores revised later with hindsight. (3) Publication dates: every row is published 31 March to
31 May, asserted to be before 1 July.

**4.13 Which feature is easiest to date wrongly?** The return-based ones (past return, past volatility): an off-by-one month would
include July. The carbon median fill could leak if computed over a later year; ours uses the same fiscal year, all published by 31 May.

**4.14 You measured Analyst_Outlook's effect on the test set. Did a test number influence a decision?** No. The exclusion rests on
the decision-time rule and the three-window correlation; the test error is reported only to show the size of the damage, labelled
"diagnostic only" in the code. The column would be excluded whatever its test error.

**4.15 Could a smaller leak hide in another feature?** **[post-check]** We scanned all 16 numeric features: the largest within-year
rank correlation with next year's return is 0.035 in absolute value (Analyst_Outlook: 0.68). And a leak would show up as test skill;
no model beats the naive forecast.

**4.16 Hyperparameters.** RF `max_depth`: how many splits a tree can make (complexity); `min_samples_leaf`: the smallest group a leaf
may hold (smoothing). GB `learning_rate`: how much each new tree corrects the previous ones (smaller is slower and more stable);
`max_depth`: complexity of each small tree. Subsample 0.8 was fixed (each tree sees a random 80% of rows: stochastic boosting,
less variance), as were the numbers of trees (150 and 100).

**4.17 Would a larger grid change the conclusion?** Unlikely: the eight settings differ by 28.90 to 29.09 in CV, less than the fold
spread (about 0.3), and in time order the naive forecast wins. More tuning fits noise.

**4.18 Shallow models, low learning rate: what does that say?** CV prefers heavily smoothed models: RF with 60-row leaves (depth 6), GB
with learning rate 0.03. When the signal is weak, the best model is the one closest to the average.

**4.19 Why might trees fail to beat a linear model on returns?** Low signal-to-noise: trees fit noise. Trees also cannot extrapolate
beyond training values; with the test mean at +21.6%, a tree still predicts training-like levels.

**4.20 Why no ridge or lasso?** Not required, and with 6,473 rows and 30 features OLS is not overfitting much (train 28.73 vs CV 28.88).
Ridge shrinks the coefficients towards zero, so its forecasts move towards the average; it would probably land between linear and
naive. We did not test it.

**4.21 ESG_Score and its pillars are related: what does that do?** The pillars correlate 0.55 to 0.65 with ESG_Score, so individual
coefficients are unstable (E -0.78, S -0.72 per SD) and should not be interpreted. Predictions are unaffected.

**4.22 Training mean +0.9%, test +21.6%: level shift or change in relationships? Which models suffer?** Mostly a level shift (30.9 vs
37.2 for a forecast that knew the year mean), plus no stable cross-sectional relation. It hurts all models; trees most, since they
cannot extrapolate the level.

**4.23 Largest linear coefficient on past return, learned from seven years: why fragile?** **[post-check]** It is **-3.3 per SD:
negative**. Within each year, past return has almost no rank correlation with next return (0.006), so the coefficient mostly learns
year-level timing (after weak markets came strong ones). That is seven data points. Without it the test error is 37.69, still
above 37.20.

**4.24 Walk-forward 2018 trained on three formation years: weaker early?** Yes, the 2018 forecast is the noisiest (rank correlation
-0.02). It is the minimum we accepted; starting later would shorten the backtest.

**4.25 The within-year variant did best: why would picking it be selection on the test?** We saw its backtest result first. Choosing it
now because it won is choosing on the test period. It stays a labelled robustness check.

**4.26 How reliable are impurity importances?** They favour continuous features with many split points and are computed on training
data. Permutation importance on held-out data or SHAP would be better. With no skill, importances describe noise anyway.

**4.27 Do ESG features add forecasting power?** **[post-check]** No: linear CV error 28.876 with the ESG and carbon features, 28.865
without. Clean test: compare CV or time-ordered errors with and without them, as here.

---

## 5. Perspective D: portfolio management and the committee

**5.1 94 names (19 with the floor), equal weight: could you trade the smallest at 20 bp?** Probably not. 20 bp is the assignment's
convention and optimistic for small caps. Higher costs would only lower the rules further; the conclusion would not change.

**5.2 Equal-weight benchmark vs a cap-weighted index?** Equal weight matches how the rule is built (apples to apples) and the handout
prescribes it. A committee thinks in cap-weighted terms; against such an index, the size tilt would matter.

**5.3 Turnover 0.70 to 0.82: high or low?** Note that the average includes the first year's full purchase (turnover 1.0). The ongoing
yearly turnover is about 0.65 (no floor) to 0.79 (80th floor): about two thirds of the names replaced each year. That is high for a
once-a-year rule, which shows the forecasts are unstable.

**5.4 The benchmark has no costs. With turnover 0.17 at 20 bp?** The 0.17 is mostly the first-year purchase averaged over 7 years; real
yearly turnover is about 3% (entries and exits). **[post-check]** Charging costs: 8.70% instead of 8.77%, Sharpe 0.415. The gap to the
rules widens by 0.07 points; nothing changes.

**5.5 (stretch) Capacity and tracking-error budget?** Not tested. With 19 equally weighted small names, capacity is small.
**[post-check]** Tracking error vs the benchmark: 4.4% (no floor), 6.3% (80th floor).

**5.6 (stretch) Turnover counts names, not weights: what drift does it ignore?** Between rebalancings the weights drift with prices.
Resetting kept names to equal weight costs trading, and re-weighting after an exit is free in our code. So true costs are somewhat
higher.

**5.7 Walk through the cumulative-return figure; what causes the 2022 jump?** x: months July 2018 to June 2025; y: value of 1 invested,
after costs for the rules, without for the benchmark. The jump is the holding year July 2022 to June 2023 (formation 2022): the 80th
floor +45.2% vs +22.0%. **[post-check]** 10 of its 18 picks were in Manufacturing, which returned 35.3% on average that year (all firms
about 22%); the linear model has a large positive Manufacturing coefficient.

**5.8 Formation 2022 alone, +45% vs +22%: would you show that to a client?** Only next to the full record: show the seven years one by
one and the result without 2022. One year of 18 names is anecdote, not evidence.

**5.9 Without 2022 every rule trails. How to explain to a committee?** The whole advantage rests on one year. A strategy whose record
depends on one year is not robust; that is why we say no edge beyond noise.

**5.10 How much of the 2022 gain is region or industry mix?** **[post-check]** Region little: Europe's firms returned 23.9% that year vs
about 22% overall. Industry more: Manufacturing returned 35.3%. Stock picking within that: the 18 picks averaged 43.8% (36.9%
without the top three). So it is an industry bet plus a lucky handful of names, not the score.

**5.11 Why no drawdown or information ratio?** The handout asked for return, volatility, Sharpe and turnover. **[post-check]** Max
drawdown: no floor -32.4%, 80th floor -30.2%, benchmark -28.6%. Information ratio: 0.12 (no floor), 0.42 (80th floor).

**5.12 The effect is in Europe; the floor is global. Why not a Europe-only tilt?** The handout prescribes a global floor. **[post-check]**
A Europe-only portfolio long the top E quintile and short the bottom: +7.7 points a year in 2021 to 2024 (t 2.86), +3.6 in 2018 to 2024
(t 1.77). But this is in-sample: we chose Europe and 2021 after seeing the results, so it is not a tradable track record.

**5.13 Turn +3.08 into a portfolio.** Top and bottom quintile are about 2.8 SD apart, so about 8.6 points in theory; the post-check
long-short earned 7.7 a year (2021 to 2024) after 20 bp costs on both legs, with about 41 names per leg and turnover of about 0.4.
In-sample, see 5.12.

**5.14 ESG for return vs for values: which did you answer?** For return (is there a premium?). For values-driven investors our result is
relevant too: in this sample the floor did not cost return, but it did cost diversification.

**5.15 Slides say "plausible", memo says "does not survive as an investment case". Consistent?** Yes: different questions. Statistically,
the Europe association is plausible. As an investment case it fails: one cell of 14, four years, one provider, not shown tradable out of
sample.

**5.16 What would change your mind, and how long to wait?** Slide 7: the Europe effect holds on the next years; a model beats the
simple average on unseen years; a rule beats random portfolios; and the advantage does not depend on one year. Each year adds one yearly
slope; with four slopes and 3 degrees of freedom, you need two to three more years.

**5.17 If the committee insists on an ESG tilt, how to build it?** Best-in-class within each industry and region (so it is not a region
bet), a moderate tilt instead of excluding 80% of the universe, with a tracking-error limit. Do not expect a premium.

**5.18 How to monitor Europe; what triggers a revisit?** Each July, add the new European yearly slope and re-run the years-as-unit
test. Revisit if the next two slopes are positive and the test falls below 5%; drop it if a slope turns clearly negative.

**5.19 Why would survivorship be harder to see with real data?** Databases often drop dead firms or merge their histories, and there is
no "current universe" file to compare with; you need a survivorship-free database with delisting returns.

**5.20 Why are real costs not constant?** They depend on firm size, liquidity, trade size relative to volume, volatility and market
stress (spreads widen in crises).

**5.21 Which audit check first on real data?** Point-in-time and publication dates (leakage), then survivorship. They create fake edges;
the others only add noise.

---

## 6. Weak spots all four perspectives agree on

**6.1 Is the model useless?** → 1.2. On this data, yes: no out-of-sample skill. Not having a model would have been better.

**6.2 How can the naive forecast have R² -0.45?** → 1.2: it predicts +0.9% when the test years averaged +21.6%, and R² is measured
against +21.6%.

**6.3 Wrong choice or right process with a bad outcome?** Right process, honest outcome. The handout grades the process: select on CV,
report test once. Switching after seeing the test would turn the test into a second training set.

**6.4 Your time-ordered check favoured naive. Why not act on it before the test?** It was a check after the prescribed selection, not the
selection rule; changing the rule after a diagnostic is itself selection. The naive forecast is the baseline in the handout, not a
candidate. And it gives every firm the same forecast, so it cannot rank firms for the backtest.

**6.5 The backtest used a model with rank correlation about +0.01. What does it test?** Whether the prescribed pipeline produces a
tradable edge after costs. With no skill we expect benchmark-like results plus noise, which is what we found. That is the point: it
shows the "edge" of 11.4% is noise and one year.

**6.6 Firms or years as the unit?** → 1.7, 3.10. Years.

**6.7 Four years, one region, one period, found after looking: data mining?** It would be if we had stopped at p = 0.0013. We corrected for
the 14 cells, reported years as the unit (0.09), labelled the follow-up tests exploratory, and conclude "plausible, not proven".

**6.8 If real, why is 2021 only +0.35?** We cannot say from four points. Either the effect started in 2022, or 2021 was a noisy year
(its interval runs from -2.91 to +3.60). This is exactly why we do not call it proven.

**6.9 Interval mostly positive. Isn't "probably positive" fair?** 80% of the bootstrap draws are positive, so "more likely positive than
negative in this sample" is fair. But that is not evidence of skill: it rests on one year, and 11% of random portfolios did as well.

**6.10 With 84 months, how large must a Sharpe difference be?** The interval implies a standard error of about 0.14, so a difference of
about +0.27 or more would be needed to exclude zero: more than double the +0.11 we have.

**6.11 Any direct evidence of leakage, such as a date?** No: the column has no separate date; it shares its row's publication date.
The evidence is the pattern (0.68 next, about 0 before) and the implausible skill.

**6.12 If you could not prove it, would you still exclude it? Your rule?** Yes. Rule: if we cannot show a feature was known on 1 July with
that value, it does not enter. The cost of wrongly excluding is small; the cost of wrongly including is a fake edge.

**6.13 Fitted only on firm-years with 12 months: doesn't training drop failures?** Yes, 302 firm-years of exiting firms (fewer than 12
months) are not in the fitting sample, as in the starter. But forecasts are made for all firms, the backtest holds leavers until their
last month, and **[post-check]** exits are unrelated to the E score. With real data you would add partial-year and delisting returns.

**6.14 (stretch) Delisting returns?** The code gives a leaving firm its returns until its last month, then re-weights the rest.
**[post-check]** Leavers' last-month returns average +0.70% vs +0.78% for all months, so the simulated exits carry no delisting loss. In
real data, missing delisting returns are a known bias (Shumway 1997): delisted firms often lose heavily in the last month.

**6.15 Slide 3 RF 37.59 vs slide 4 tuned RF 37.93?** Different models. 37.59 is the audit forest: the starter's design (300 trees,
depth 3, leaf 20) on the base features, built only to measure the leak. 37.93 is our tuned forest (150 trees, depth 6, leaf 60) on
all 30 features.

**6.16 213 rows vs 94 rows?** 213 rows in the whole panel have a score at 0 or 100; 94 of them are in the training sample, and the
effect removes those 94 (38.10 to 38.00).

**6.17 Benchmark 4.62% vs 8.77%?** Different windows: formation years 2015 to 2025 (126 months, including the weak half year 2025) vs
2018 to 2024 (84 months).

**6.18 GB tuned once on 2015 to 2021, used from 2018: look-ahead?** Yes, a small one, and the handout allows it if stated. It only
affects the gradient-boosting robustness check; the selected linear regression has nothing to tune. No return values of later years
enter the early fits.

**6.19 (stretch) 181 firm-years had 13 months, but the count rises by 180.** **[post-check]** 181 firm-years went from 13 to 12 months
and became usable; one went from 12 to 11: a leaving firm with 11 real months plus a duplicate had looked like a full year. Net +180.

**6.20 (stretch) 0.010 and 0.056 in the audit vs 0.005 and 0.049 in task (c)?** Different samples. The audit uses the model panel
(formation years 2015 to 2024, 9,182 rows, needs 12 months of past returns); task (c) uses 2013 to 2024 (11,752 rows), because the
score needs no return history.

---

## 7. Do you understand the numbers on your slides?

**Slides 1 and 2.** 1,376 firms in the panel; 389 have their last fiscal year before 2025. 84 months = formation years 2018 to 2024 ×
12 = July 2018 to June 2025. 2018 is the first year with three earlier formation years (2015 to 2017) to train on; 2025 has only six
months.

**Slide 3.**
1. The mean market value over all 14,250 firm-years. **[post-check]** The median barely moves (4,882 to 4,683): the mean jumps because
   the 28 firms were all of the 100 largest firm-years.
2. Firm-years with exactly 12 holding months in the starter's model panel.
3. 37.59 and 29.14: the audit random forest (starter design, base features) without and with Analyst_Outlook; 37.20: the naive forecast.
4. 4.62% vs 5.18%: formation years 2015 to 2025, 126 months.
5. Within-year rank correlation of the E score with the next 12-month excess return, averaged over years: original vs restated.
6. 38.10 to 38.05 and 38.10 to 38.00: the linear test error without the carbon features, and without the 94 clipped training rows. Our
   treatments do not drive the results.
7. The six new features: see 1.6.

**Slide 4.**
8. 37.2: the naive forecast (+0.94% for every firm).
9. The naive forecast is one number; leaving out a fifth of the firms barely changes it. Nothing to overfit, so train equals CV.
10. The average 12-month total return of all firm-years in the test years (2022 to 2024) vs the training years (2015 to 2021).
11. 30.9 knows each test year's average return, which nobody knows in advance: a reference point showing how much is level shift.
12. The gap between the best and worst of the three models' CV errors: 28.876 to 28.921, 0.045.
13. A slightly reversed order: firms forecast higher did slightly worse. At -0.02 it is effectively zero.

**Slide 5.**
14. The within-year standard deviation of the E score: 16.5 to 17.8 across years, about 17.
15. Not adjusted: a clustered 95% interval for that cell alone.
16. 0.018 is Holm-adjusted; raw 0.0013 (0.0013 × 14 = 0.018).
17. Four yearly slopes, 3 degrees of freedom.
18. Seven regions, each its own regression. The six dummies are in the task (b) model: one region (Africa) is the reference category,
    to avoid perfect collinearity.
19. 814 firm-years, 223 firms.

**Slide 6.**
20. Return: geometric, (product of (1 + monthly return))^(12/84) - 1. Volatility: monthly SD × √12. Sharpe: see 3.20.
21. Fewest names (about 19), so the least diversified.
22. 0.533 - 0.419 = 0.114.
23. The first year counts as a full purchase (1.0), averaged over 7 years, plus about 3% a year from firms entering and leaving.
24. 10% of the pool: about 945 firms, so 94; the 80th floor leaves about 189, so 19 (18.6 on average).
25. The floor alone adds nothing: all high-score firms earn the benchmark (8.9% vs 8.8%).

**Slides 7 and 8.** "Error 29.1 instead of 37.6": the audit random forest with and without Analyst_Outlook. Testing "beats random
portfolios" on new data: each July draw 1,000 random portfolios of the same size from the same pool; the rule must land above the 95th
percentile, and not in only one year.

---

## 8. Course concepts the lecturer may connect to

**8.1 Regression or classification? Logit for "beats the median"?** Regression (a continuous return). As classification ("beats the
year's median"), classes are balanced 50/50 by design. Report AUC (it measures ranking, which is what a stock-picking rule needs), plus
accuracy, precision and recall. With a rank correlation near zero, expect AUC near 0.5.

**8.2 Why does a random 80/20 split fail for a panel?** → 1.15. Neighbouring years of one firm would land on both sides, and the
future would help predict the past.

**8.3 RMSE, and why it punishes large errors more than MAE.** RMSE squares errors before averaging, so one 100-point miss counts as much
as a hundred 10-point misses. With fat-tailed returns, RMSE is driven by a few extreme firms; MAE is more robust.

**8.4 Train, CV, test error; where is overfitting?** Training error is on data the model saw (lowest: RF 28.11). CV is on unseen companies
from the same years (about 28.9). Test is unseen years (37.8 to 38.1). Overfitting shows as train well below CV: the RF has the lowest
train error but not the best CV or test error.

**8.5 "Don't trust a wonderful algorithm without careful internal validation": how does your work follow it?** Our only wonderful result,
the RF with Analyst_Outlook (29.1), was a leak. Everything else was validated: grouped CV, time-ordered check, one test, walk-forward,
bootstrap, random portfolios.

**8.6 Prediction vs causality: task (b) vs (c).** (b) asks "can we forecast?" and is judged on out-of-sample error; we do not care why.
(c) asks "where is E associated with returns?" and needs comparable peers and honest uncertainty. Neither proves cause.

**8.7 The Week 2 firm-size example and your Europe result?** Size could drive both scores and returns. **[post-check]** Here it does not:
E is uncorrelated with size, and with a size control Europe stays at +3.06.

**8.8 Ladder of causality?** Rung one, seeing (association). Doing would need an intervention, such as an exogenous rating change or
index inclusion; imagining would need a counterfactual model.

**8.9 Accurate forecast, not profitable after costs, impact, risk: where does your backtest show it?** Costs drag 0.28 to 0.33 points a
year, turnover is high, and the 80th floor has the highest volatility. And there was no accurate forecast to begin with.

**8.10 "Other traders exploit obvious signals": the Europe premium?** If it were known and real, buying would raise prices and the premium
would vanish, possibly after a one-off repricing gain. One more reason not to invest on four years.

**8.11 "A relationship that worked yesterday may disappear tomorrow."** Our 2021 break is exactly that: before 2021 there is nothing in
Europe. And the models' main coefficient, on past return, was learned from seven market years and did not carry into the test years.

**8.12 Bagging vs boosting in two sentences.** Bagging (random forest) trains many deep trees on bootstrap samples in parallel and
averages them, which reduces variance. Boosting trains small trees one after another, each correcting the errors of the previous ones,
which reduces bias.

**8.13 Explain one method beyond the course to a classmate.** Pick Holm: *"If you test 14 regions, one can look significant by luck. Holm
sorts the 14 p-values: the smallest must be below 5%/14, the next below 5%/13, and so on. Europe's 0.0013 passes 0.0036; nothing else
passes."* (Alternatives: random portfolios, see 3.24; Fama-MacBeth, see 3.9.)

**8.14 Explain one gradient-boosting forecast to a committee or regulator.** Use SHAP values: for one firm, they split the forecast into
the baseline (training average) plus a contribution from each feature, for example "+2 points because it is in Manufacturing, -1 point
because last year's return was high". Not computed in our notebook.

---

## 9. Process, teamwork and use of AI

✎ = put it in your own words; the facts are given.

**9.1 Who did what; how does everyone understand every step?** Memo roles: Fabian data, modelling and analysis lead; Laurin writing lead
(memo); Jan presentation lead (slides and talk). ✎ How you shared understanding: results sheets per task with plain-language guides,
the outline for Laurin, the presentation guide with every decision, and joint review of each result.

**9.2 Laurin or Jan: the decision-time rule in the code.** `Formation_Year = Year + 1`; an `assert` stops the notebook if any row was
published on or after 1 July of the formation year; past returns use July Y to June Y+1 only; the target is July Y+1 to June Y+2;
Analyst_Outlook is asserted not to be in the feature list. Laurin and Jan should rehearse this one aloud.

**9.3 You used Claude: how did you verify the code?** → 1.20. ✎ Add concrete examples you personally checked.

**9.4 What would you do with more time?** Test the Europe result on more years and with a second rating; run the backtest with a
within-industry-and-region best-in-class floor; use a cross-sectional target or a ranking loss; try ridge regression.

**9.5 What surprised you most?** ✎ Suggestion: that one innocent-looking column (Analyst_Outlook) would have produced a convincing
forecasting edge, and that the restated scores turned a nothing into a global "premium".

**9.6 Does the notebook run top to bottom in Colab? Reproducibility?** Yes, verified with a fresh "Restart session and run all" before
hand-in, same numbers as the local run. Seeds fixed (42 for the models, 12345 for the bootstrap, 2026 for random portfolios) and fixed
CV folds (company rank modulo 5). Tuning took about two minutes on Colab (138 s in a test run).

**9.7 How did you check every memo number comes from the notebook?** The appendix maps each number to its notebook cell ("(c) Step 2"
etc.); the numbers were cross-checked against the notebook output and results.json; the coaching led to one consistent value (3.08)
everywhere.

**9.8 Memo length?** Cover page, three-page memo (pages 2 to 4, sections 1 to 6), appendix A1 to A7 (pages 5 to 8). The coaching
confirmed that the cover does not count.

---

## 10. Questions that only appear in version 1

### Big picture

- *Economic idea of an ESG premium?* High-E firms earn more if the market underprices good environmental behaviour (mispricing that
  corrects), or if high-E firms carry a risk investors want paying for. They earn nothing extra if prices already reflect it, and even
  less if investors accept lower returns for green holdings (Pástor, Stambaugh and Taylor).
- *If already priced in, what would you see?* No relation between the score and later returns, which is what we see everywhere except
  Europe from 2021.
- *Past premium means lower future returns?* Possibly: a repricing gives high realised returns once, then lower expected returns (2.19).
- *Premium relative to what?* For the score: industry peers in the same year (task c). For the rule: the equal-weight benchmark and the
  naive forecast.
- *What can simulated data test?* Whether the method finds planted problems and a planted relationship. Not how real markets behave.
- *Why is the audit first?* Every later number depends on it; one column alone would have faked the model result.

### Data audit

- *Most dangerous problem?* Analyst_Outlook: it creates a false edge. *Hardest to detect?* The unit error (needs a cross-check
  between columns) or the restatement (needs a comparison with outcomes).
- *Why measure effects one at a time; does order matter?* So each effect is attributable to one problem; with all fixes together you
  cannot say which did what. The effects do not add up.
- *Threshold -1.5 log10 and "more than half of rows"?* A factor of 1,000 is 3 log10 units; -1.5 sits halfway between the two clusters.
  Requiring more than half of a firm's rows avoids flagging a firm for one odd year.
- *Why exactly 1,000, not 1,024 or 100?* The second cluster sits about 3.0 log10 units off, and after dividing by 1,000 it merges with
  the main cluster (figure A1.1). A factor of 100 would leave it 1 unit off. Thousands vs units is the typical real-world error.
- *Unit-error firm with missing environmental data?* A firm could be missed only if it lacks environmental data in most years. All
  three figures are missing in only 13% of rows, so it is unlikely; we fix every row of a flagged firm because the unit is a property of
  the firm's reporting.
- *Which features does it affect?* log revenue and log market value. log(market value / revenue) is **not** affected, because both are
  1,000 times too large and the ratio cancels. Carbon intensity (carbon / revenue) is.
- *Keep the first duplicate, not the average?* The copies differ by at most 0.01 points, so the choice cannot matter; first is simplest.
- *How do 300 duplicates remove 181 firm-years?* The holding-month count becomes 13, and the starter keeps only firm-years with exactly 12.
- *Duplicates in the backtest?* Mildly: the monthly mean would count a firm twice in that month.
- *Survivorship example?* Mutual-fund databases that drop closed funds overstate average fund returns.
- *Why do survivors look better?* Firms that leave tend to do badly before leaving; dropping them removes the losers.
- *Firm leaving mid-year?* Model: not fitted (needs 12 months). Backtest: held until its last month, the rest re-weighted equally.
- *Why did the 389 firms leave?* Unknown; the data do not say. With real data you would need the delisting reason and return.
- *Restated history only?* Archive your own snapshots from now on; ask the provider for a point-in-time product; or lag scores and
  treat old history as suspect.
- *Is the same-year median fill a look-ahead problem?* No: all rows of fiscal year Y are published by 31 May of Y+1, before formation.
- *Why drop raw water and energy?* Same missing pattern as carbon, strongly related to it and to size; carbon intensity summarises the
  footprint.
- *Could missing data explain why only Europe shows it?* Europe has the fewest gaps (6.3%), but gaps differ between firms, not within
  the slope; disclosers only, Europe stays +3.33 [post-check].
- *Why keep the 0/100 rows?* We cannot tell clipped from real values, and removing them changes nothing (38.10 to 38.00).
- *What is a -95% month? Why keep it?* 8 of about 172,000 returns, none in a firm's last month (so not delisting), nothing below -95%,
  while the tail thins out before it. It looks like a floor for a near-total loss. We kept them because we cannot tell them from real
  values; the coaching left the choice to us.
- *Why 1 July; why fiscal year Y and formation Y+1?* All reports are out by 31 May, so 1 July is the first date when the whole fiscal year
  is known for every firm.
- *Why is Year not a feature?* A new year is never in training; the model would learn year effects that cannot be known in advance.
- *Why drop one category in one-hot encoding?* With all categories plus an intercept the columns are perfectly collinear (dummy trap).
- *Why 12 months of past returns?* Past return and volatility need a full window to be comparable. Same row count as the starter
  (10,410).
- *Rows?* 6,473 training, 2,709 test; about 890 to 930 firms per formation year.

### Forecasting

- *Why 2015 to 2021 / 2022 to 2024?* Set by the handout.
- *Why evaluate the test "once"?* Each look lets you adjust, and the test becomes training data.
- *Standardise for linear but not trees?* Trees split on thresholds and do not care about scale.
- *Read slide 4:* three bars per forecast: train (light), CV (mid), test (dark); the yellow bar is the naive test error to beat.
- *RMSE of 37 in plain words:* the typical forecast misses the one-year return by about 37 percentage points, larger than most returns.
- *Linear beats naive in all 5 CV folds but loses on the test: how?* The folds share the training years, so a stable within-period gain
  does not carry to new years (4.6).
- *Why not include the naive forecast as a candidate?* It is the baseline the handout requires every model to beat, and it cannot rank.
- *Why does RF reduce variance, GB reduce bias?* → 8.12.
- *RF has the lowest train error but not the lowest test error?* Overfitting: it learned training noise.
- *Most important features: economic sense?* Linear: past return (negative, year timing), industry indicators (Manufacturing, Energy,
  Utilities, Technology), carbon intensity (negative), valuation. GB: past return, growth, valuation, Manufacturing, past volatility.
  Mostly industry and market timing, not firm-level skill.

### Where ESG pays

- *Industry-by-year effect vs a simple industry control?* A simple control assumes each industry's advantage is the same every year;
  industry-by-year lets each sector have its own boom or bust each year.
- *Why start 2013?* The score needs no past-return history, so two more years are usable.
- *Why leave out 2025?* Only six months of returns; not a 12-month outcome.
- *Fama-MacBeth power with 3 degrees of freedom?* Very low: you need t > 3.18. A true effect of this size would often be missed.
- *Was p = 0.09 Holm-corrected?* No. Corrected for 14 cells it would only be weaker. We report it as the honest caveat, not as a test
  Europe must pass.
- *+3.08, interval 1.20 to 4.96?* → 1.10; the true effect plausibly lies between 1.2 and 5.0 points, all positive.
- *Pooled effect is zero: why can pooling hide a local effect?* Averaging Europe's +3.08 with six regions near zero (or negative)
  dilutes it to about zero.
- *Association vs tradable return?* A tradable return needs a portfolio formed in real time, costs, and out-of-sample persistence. The
  regression shows none of those.
- *What would make it "proven"?* Holding on new years (years as the unit below 5%), on another provider, and in a real-time portfolio
  after costs.
- *Restated: Europe before 2021 and Asia from 2021 look significant. Lesson?* Hindsight creates false discoveries; always test with what
  was known at the time.
- *0.16 correlation of the restatement with later returns?* The revision "knows" future returns, the signature of hindsight (2.12).
- *If you had used the restated file without checking?* We would have reported a global ESG premium (2.14).
- *Regulation or fund flows (SFDR, taxonomy)?* Possible real-world stories; in our data the generator chose the break. → 2.18.
- *A few firms or one industry driving Europe?* **[post-check]** No: leaving out each industry in turn gives 2.62 to 3.43.

### Backtest

- *The rule step by step:* 1 July: forecast each firm with a model trained on earlier years; apply the floor; buy the top 10% by forecast
  at equal weight; charge 40 bp on the replaced share; hold to 30 June; repeat.
- *Walk-forward?* Each year the model is refitted only on years an investor would have had.
- *Why start 2018?* At least three earlier formation years (2015 to 2017) to train on.
- *Why equal weight?* As in the starter and the benchmark; value weight would be dominated by a few large firms.
- *Top quintile instead of decile?* More names, less noise, a result closer to the benchmark. Not tested.
- *Floor before or after ranking?* Before: restrict the pool, then take the top 10% of it. After would mean the top decile intersected
  with the floor, giving fewer and different names.
- *19 names?* Results on 19 names are dominated by a few stocks: the 2022 result is exactly that.
- *What does "20 bp per unit of one-way turnover" mean, why 40 bp?* Replacing a share of the portfolio means selling it (20 bp) and buying
  the new names (20 bp), so 40 bp times the replaced share, charged in the first month.
- *Turnover 0.70?* On average 70% of the names change each year, including the first-year purchase (5.3).
- *Cost drag 0.28 to 0.33 points a year?* Turnover × 40 bp. It changes no conclusion.
- *Geometric return, arithmetic Sharpe?* The geometric return is what an investor actually earns; the Sharpe ratio is defined on mean
  and standard deviation of monthly excess returns.
- *Sharpe difference of 0.11 in practice?* About 2 points more return at the same volatility, if real; here not distinguishable from zero.
- *Why a percentile interval?* Simple, no assumption that the bootstrap distribution is normal.
- *11% to 19% of random portfolios as a p-value?* A one-sided p of 0.11 to 0.19: not significant.
- *Why does the floor not cost return when exclusion should reduce opportunities?* The excluded firms were not systematically better,
  and the model had no skill to lose. Excluding costs nothing when the selection is random either way.
- *Test years only, over 21% a year: why a problem?* A strong market lifts every rule; the rule-minus-benchmark gap (21.9% vs 21.4%) is
  what counts, and it is small.
- *Leaving out 2025 cherry-picking?* No: we report it as a check; including it lowers every rule and the benchmark by 1.6 to 2.3 points
  and the ranking stays.
- *Gradient boosting earned only 8.1%: does that change (b)?* No; it confirms that no model has skill. The ordering of models in the
  backtest is noise too.

### Real data (keep short in the Q&A)

- *Four things harder with real data?* Raters disagree, scores get revised, failed firms vanish quietly, costs vary.
- *Why would a filter become a sector bet?* Real scores differ by sector (for example Energy low, Technology high); in our data they
  differ by region instead (2.2).
- *New problems with real data?* Corporate actions (splits, mergers), currencies, delisting returns, stale prices of illiquid stocks,
  changing industry classifications.

### Course concepts

- *Efficient market hypothesis: consistent?* Mostly yes: no forecasting skill and no rule beyond luck. The Europe association is the one
  possible exception, and too weak to reject efficiency.
- *Risk premium or mispricing?* A risk premium would be stable and compensate a risk; a mispricing would be corrected and disappear.
  Four years cannot tell them apart.
- *How does a regression tree predict?* It splits firms by thresholds (for example past return above x) into leaves and predicts the
  leaf's training average.
- *Why can trees capture interactions, and why did it not help?* Splits on one feature inside another create interactions automatically.
  It did not help because there was no stable signal to capture.
- *Bootstrap, and where?* Resampling the data with replacement to see how much a statistic moves by chance: the Sharpe difference
  (task d), and inside the random forest.
- *Why methods beyond the course?* Each answers an investor question the course tools could not: fixed effects (fair peers), clustering
  and Fama-MacBeth (how much evidence), Holm (many tests), random portfolios (luck). Coaching: any method is fine if argued.
- *Regulator: why is this stock in the portfolio?* The forecast and its decomposition (coefficients times feature values for the linear
  model; SHAP for boosting), the floor check, and the date of every input.

### Process

- *What would you tell the next group to check first?* Whether every column could be known on the decision date.
- *What did the coaching change?* One consistent 3.08 everywhere; naive forecast explained on the slide; one yellow highlight per slide,
  explained; simpler ESG slide (from 2021 only, with intervals); slide 7 as recommendation and lessons; memo as a decision memo with
  the methods appendix (A6).
- *Runtime?* Tuning about two minutes on Colab; the whole notebook a few minutes.
