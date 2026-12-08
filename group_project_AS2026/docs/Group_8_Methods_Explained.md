# Group_8 methods explained: model choice, regression and tests, backtest

A plain-language walk through the three analytical parts of our assignment, told the way we tell it in the talk: as advisors
answering an investor's questions. It covers how we chose a forecasting model (task b), what the regression and its tests mean
(task c), and how the backtest works (task d). Every method is explained in words and with our own numbers; formulas appear only
where they help. All numbers are from the submitted notebook and memo unless marked [post-check] (computed after hand-in with the
notebook's code). A short "How to say it" box ends each part.

---

## 0. The story: who we are and what the client asks

We are a team of **advisors**. Our client is an investor whose **investment committee** asks us one question: *should we invest on
ESG scores, or on a stock-picking model?* The economic idea behind it: if good environmental behaviour is not yet reflected in share
prices, companies with high scores should earn more than comparable companies; if prices already reflect it, there is nothing extra
to earn.

The client decides **once a year, on 1 July**, using only what was published by then (the annual reports out by 31 May, the returns
up to 30 June), and holds the chosen shares for 12 months. Every method below answers one of the committee's questions, and every
answer ends in advice:

- **Task (b):** can a model tell us which companies will do best? → choosing and testing a forecasting model.
- **Task (c):** do greener companies earn more than comparable ones, and where? → the regression and its tests.
- **Task (d):** would following such a rule have made the client money after costs? → the backtest.

Our advice, in one line: **do not allocate capital on this evidence**; revisit the one positive signal (Europe from 2021) if it holds
on new data. The data are simulated by the course, so they test our method rather than the real market; we treat them as if real.

---

## 1. Choosing the model (task b)

### The client's question

On 1 July, can a model tell the client which companies will earn the most over the next 12 months (July to June), better than a simple
average? The forecast may only use what the client knew on 1 July. The target is the **total** 12-month return in percent. The inputs
are 30 features (company data, ESG scores, past return and volatility, plus industry and region indicators); Analyst_Outlook is
excluded because it behaves as if it knew the future, and would have sold the client a forecasting edge that does not exist.

### The yardstick: a naive forecast and RMSE

Before we recommend that the client relies on a model, it has to beat the simplest forecast the client could make for free: give every
company the **average return of the training years**, which is +0.94%. If a model cannot beat that, it has no skill worth paying for.

We measure the size of the mistakes with the **RMSE** (root mean squared error): take each error (actual minus forecast), square it,
average the squares, take the square root. Squaring makes large misses count more, and the root brings the result back to percentage
points. Example: firm A returns +30% and firm B −10%, both forecast at +1%. The errors are 29 and −11, so
RMSE = √((29² + 11²) / 2) = √481 ≈ 21.9 points. Read it as "the typical miss". Our RMSEs are around 29 to 38 points: single-stock
returns are very noisy, and the question is only whether a model is a little better than the naive one.

### The three models

- **Linear regression.** Return = constant + a weight × each feature. The features are standardised (mean 0, SD 1), so each weight
  reads "points of return per one SD of the feature". Simple, stable, easy to explain to a committee, and it can only draw straight lines.
- **Random forest.** A tree asks yes/no questions ("past return above 10%? Industry Manufacturing?") and predicts the average return
  of the companies that end up in the same leaf. One tree is unstable, so the forest grows 150 trees, each on a random resample
  of rows and features, and averages them. Averaging cancels much of each tree's noise.
- **Gradient boosting.** Also trees, but built one after the other: each small tree corrects the errors the previous ones left,
  and a learning rate shrinks each correction so the model learns slowly (100 trees, each on a random 80% of rows).

Both tree models were tuned on a small grid. Random forest: depth 3 or 6, smallest leaf 20 or 60 companies; chosen depth 6, leaf 60.
Gradient boosting: learning rate 0.03 or 0.1, depth 2 or 3; chosen 0.03 and depth 3. Note what was chosen: big leaves and a slow
learning rate, the most smoothed settings. When the signal is weak, the best model is the one closest to the average.

### Train, cross-validation, test

- **Training error:** how well the model fits the data it learned from. Always flattering, because the model has seen the answers.
- **Cross-validation (CV):** split the training years' companies into 5 groups; fit on 4, measure the error on the fifth, rotate,
  average. This is our honest estimate inside the training data, and **the model is chosen on CV**.
- **Test:** the formation years 2022 to 2024, untouched until the very end and opened once, like an exam paper. This is the closest
  we get to showing the client how the model would have done on years it had never seen.

The folds are **grouped by company**: all years of one company sit in the same fold. Otherwise the model would see a firm's 2017 in
training and its 2018 in validation, recognise the firm and look better than it is. The folds are fixed (company rank modulo 5), so
the result is identical on every computer.

| Model | Train | CV | Test 2022-24 |
|---|---|---|---|
| Naive forecast (+0.94% for every firm) | 29.16 | 29.16 | 37.20 |
| Linear regression (chosen) | 28.73 | 28.88 | 38.10 |
| Random forest | 28.11 | 28.92 | 37.93 |
| Gradient boosting | 28.28 | 28.90 | 37.84 |

How to read it: in training, the forest fits best (28.11), but in CV that advantage disappears. That gap between train and CV is
overfitting: the trees memorised noise. On CV all three models beat the naive forecast by about 0.3 points and lie within 0.05 points
of each other, while the CV error itself varies by about 0.32 from fold to fold. So choosing linear regression was **a tie, not a
win**; we kept the simplest model because more complexity bought the client nothing.

### Why the test error is so much higher

All models, including the naive one, jump from about 29 to 37 or 38 on the test years. The reason is the market, not the models: the
average 12-month return was +0.9% in the training years and **+21.6% in the test years**. Every model was centred on a level of about
1%, so every forecast missed by about 20 points on average before any company-level skill could matter. A forecast that knew each
test year's average would have scored 30.91. On the test years, all three models are worse than the naive forecast.

### R² and rank correlation

**R²** compares a model with a reference forecast: R² = 1 − (model RMSE / reference RMSE)². The reported test R² of −0.52 uses the test
years' own average as the reference (that is what the standard function does), so it mostly measures the missed +21.6% level. Against
the fair reference, the training average, it is 1 − (38.10 / 37.20)² ≈ **−0.05**: slightly worse than the naive forecast.

For the client's portfolio only the **ranking** of companies matters (buy the top 10%), not the level. The **rank correlation**
(information coefficient) between forecast and actual return is −0.02 on the test years, and +0.07, −0.05 and −0.09 year by year: no
ranking skill either. A time-ordered check points the same way: validating on each of the years 2017 to 2021 with models trained only
on earlier years, the naive forecast wins (30.46 vs 30.63 to 30.77).

### What it means for the client

A model that cannot beat the average cannot be used to pick or size positions. Our advice: **do not pay for a model-based stock
selection**; on this data, a more complex model did not buy more accuracy.

> **How to say it:** "The committee asked whether a model can pick the winners. We compared a linear regression, a random forest and
> gradient boosting with the simplest possible forecast, the training average. Chosen on cross-validation, linear regression won by less
> than the fold-to-fold noise, so it is really a tie. On the test years 2022 to 2024, no model beat the simple average, and the ranking
> of companies was no better than chance. So our advice is: do not rely on a model to pick stocks."

---

## 2. The regression and its tests (task c)

### The client's question

If the client prefers companies with a better Environmental score, do those companies earn more than comparable companies, and does
that depend on the region and on the period (before or from 2021)? This is not about forecasting; it is about **measuring a
relationship**, and how sure we can be that it is real before the client bets money on it.

### The ingredients

- **Standardised score.** Each year, the Environmental score is turned into a z-score: (score − that year's average) / that year's SD.
  One unit means one SD, about **17 points**. Because it is done within each year, the drift of the scores over time does not matter.
- **Excess return.** The 12-month return minus the risk-free rate, as the handout asks: what the client earns beyond a safe investment.
- **Industry-by-year effects.** Each company is compared only with companies in the **same industry in the same year**. If Manufacturing
  boomed in 2022, that boom is taken out; what remains is "better or worse than your peers that year", which is the choice the client
  actually faces when picking within a sector. And since each regression covers one region, the peers are in effect the same region,
  industry and year.

### The regression

For each of the 7 regions and 2 periods (before 2021, from 2021), so **14 separate regressions**:

Excess return = β × standardised E score + industry-by-year effect + error

**β** is the answer: how many percentage points of 12-month excess return go with one SD more of E, against peers. For Europe from 2021
(814 firm-years, 223 firms) β = **+3.08**: a firm 17 points greener than its peers earned on average about 3 points more that year. In
all other cells, β is not distinguishable from zero.

### How sure can we be? Standard error, interval, p-value

β is estimated from noisy data. Its **standard error** (SE) says how much it would wobble if we had a different sample: for Europe 0.96.
The **95% confidence interval** is roughly β ± 2 × SE: 3.08 ± 1.96 × 0.96 = **+1.20 to +4.96**. It does not include zero.

The **p-value** answers: if the true effect were zero, how often would we see an estimate this far from zero by chance? For Europe,
p = 0.0013, about 1 in 800.

**Clustering by company.** A company appears in up to four years, and its returns are correlated across those years, so 814 firm-years
are not 814 independent observations. Clustered standard errors treat each company as one block of evidence. This makes the SE larger
and more honest, so we do not overstate our certainty to the client.

### Test 1: many tests (Holm)

If you run 14 tests at the 5% level and nothing is real, the chance that at least one looks "significant" is 1 − 0.95^14 ≈ **51%**. A
single good-looking cell out of 14 is therefore not impressive by itself: an advisor who searches 14 places will usually find
something. The **Holm correction** makes the bar stricter: the smallest p-value is multiplied by 14, the next by 13, and so on.
Europe: 0.0013 × 14 = **0.018**, still below 0.05. Latin America's −2.94 (raw p 0.077) becomes 0.995 after Holm: nothing. So Europe
survives the many-tests problem.

### Test 2: years as the evidence (Fama-MacBeth)

Clustering by company deals with the same firm appearing several times. But all companies in one year share that year's market
mood, so one exceptional year could create the whole result, and the client invests year after year. Fama-MacBeth asks: **does the
effect show up year after year?** Run the regression separately for each of the four years from 2021, then test whether the average of
the four slopes is above zero, using how much they vary.

Europe's yearly slopes: +0.35, +5.93, +1.81, +4.18. Average +3.07, t-statistic 2.48. With only four years (3 degrees of freedom) you
need 3.18 for 5%, so p = **0.09**. The effect is positive in every year, but four years are too few to be sure.

### Test 3: did Europe change in 2021? (interaction)

"Significant after 2021, not before" is not yet a test that something changed. The interaction test estimates the difference
directly: in Europe, is the slope from 2021 larger than before? Yes, by **+2.61** (p 0.038). Because we picked Europe after seeing the
14 cells, we labelled this test exploratory. **[post-check]** Europe against the other regions from 2021: +3.75 higher (p 0.0002).

### Test 4: point-in-time vs restated scores

The provider later restated some scores, and the revisions correlate with the returns that followed: a sign of hindsight. With the
restated scores, Europe from 2021 rises to **+4.88**. That is exactly why we use the point-in-time scores the client actually had on
1 July: the restated file makes the premium look bigger than anything the client could have traded on.

### What it means for the client

Pooling all regions, the relation is about zero (−0.12 before 2021, +0.63 from 2021). The premium is specific to **Europe from 2021**.
It passes Holm, so it is unlikely to be a lucky cell among 14, but with years as the unit it is only p 0.09. Our verdict is **plausible,
not proven**. And it is an **association**: greener firms earned more than peers, which does not show that being green caused it.
**[post-check]** It survives a size control (+3.06) and leaving out any one industry (2.62 to 3.43).

Our advice: the signal is **too narrow (one region) and too recent (four years) to invest on**. We would put it on a watch list and
revisit it if it holds on the next years of data.

> **How to say it:** "The committee asked whether greener companies earn more. We compared each firm with its industry peers in the same
> year, separately for seven regions and two periods. Only Europe from 2021 stands out: +3.08 points of excess return per SD of the
> Environmental score, and it survives the Holm correction for 14 tests. But with the four years as the evidence it is p 0.09, so it is
> plausible, not proven, and an association, not a cause. Too narrow and too recent to allocate on; we would revisit it on new data."

---

## 3. The backtest (task d)

### The client's question

If the client had followed the model's picks every year since 2018, paying trading costs, would it be better off than simply holding
all companies equally? And does an ESG floor (a minimum Environmental score) help or hurt? The backtest turns the forecast into a
portfolio and tests it month by month, as if the client had lived through 2018 to 2025 with us as advisors.

### The rule, step by step

1. **1 July, each year from 2018 to 2024.** Refit the linear model only on the years the client would have had: for July 2018,
   formation years 2015 to 2017; for July 2019, 2015 to 2018; and so on (**walk-forward**). No future data enters any decision.
2. **Apply the ESG floor (optional).** Keep only companies whose **Environmental score** is at or above that year's 50th or 80th
   percentile (about 54 to 58, or 69 to 72 points). Without a floor, all companies stay in.
3. **Buy the top 10%** by forecast, at equal weight. That is on average 94 names without a floor, 47 with the 50th floor, 19 with the 80th.
4. **Pay trading costs.** 20 basis points per unit of one-way turnover: replacing a share of the portfolio means selling it (20 bp) and
   buying the new names (20 bp), so 40 bp on the share replaced. With turnover 0.70, that costs 0.70 × 0.40% ≈ **0.28 points a year**.
5. **Hold until 30 June.** Companies that leave the data are kept until their last month, as the client would have held them
   (otherwise we would only count survivors and flatter the result).

That gives 84 months of returns, July 2018 to June 2025, compared with the **equal-weight benchmark**: every company, equal weight,
the client's no-effort alternative.

### The measures

- **Annual return:** the geometric (compound) return per year, what the client actually earns.
- **Volatility:** the SD of monthly returns × √12, the yearly ups and downs the client has to sit through.
- **Sharpe ratio:** return per unit of risk. Sharpe = (mean monthly excess return / SD of monthly excess returns) × √12. The √12 turns a
  monthly ratio into a yearly one: the mean grows with 12 months, the SD only with √12.
- **Turnover:** the share of the portfolio replaced each year, which drives the trading bill.

| Rule | Return % a year | Volatility % | Sharpe | Turnover |
|---|---|---|---|---|
| No floor | 9.39 | 16.80 | 0.457 | 0.70 |
| Floor 50th percentile | 9.59 | 17.08 | 0.464 | 0.76 |
| Floor 80th percentile | 11.39 | 18.38 | 0.533 | 0.82 |
| Equal-weight benchmark | 8.77 | 17.12 | 0.419 | 0.17 |

At first sight all three rules beat the benchmark, and the strictest ESG floor does best. Before we put that in front of the committee,
three checks ask whether it is skill or luck.

### Check 1: bootstrap of the Sharpe difference

The 80th-floor rule beats the benchmark's Sharpe by 0.11. Is 0.11 more than noise? Imagine the 84 months as 84 cards, each with the
rule's and the benchmark's return of that month. Draw 84 cards **with replacement** (some months twice, some not at all), compute the
Sharpe difference, and repeat 5,000 times. The middle 95% of the results runs from **−0.16 to +0.38**. It includes zero, so the
advantage cannot be told apart from luck.

We draw the **same months for both** because rule and benchmark move together with the market; the bootstrap keeps that link and
measures only the noise of the difference. A block bootstrap (12-month blocks, to keep runs of months together) gives a narrower
interval (−0.07 to +0.31) that still includes zero.

### Check 2: random portfolios

The bootstrap asks "could the time series be noise?". Random portfolios ask "could monkeys pick as well?". Each year we drew 1,000
random portfolios of the same size from the same pool, with the same costs. Between **11% and 19%** of them did at least as well as our
rules. So the picks are within what luck produces: the client would be paying for selection that a random draw matches.

### Check 3: where does the return come from?

- **The filter alone.** Buying all companies above the 80th percentile, without any forecast, earns 8.88%, the same as the benchmark
  (8.77%). The ESG filter itself adds nothing.
- **One year.** In formation year 2022, the 80th-floor portfolio returned **45.2%** vs 22.0% for the benchmark, with only 18 names.
  **[post-check]** 10 of them were in Manufacturing, which returned 35.3% that year. Without 2022, every rule falls **below** the benchmark:
  6.05, 6.20 and 6.58 vs 6.70.

### What it means for the client

Our model has no measurable skill, so the backtest cannot either. The ESG floor did **not cost return** in this sample, but it cost
diversification (19 names instead of 94), higher volatility (18.4% vs 16.8%) and more trading (turnover 0.82). The higher return
rests on one year and one industry, not on a repeatable edge. Our advice: **an ESG floor is not a free lunch**; do not allocate to
these rules on the strength of this backtest.

> **How to say it:** "The committee asked whether a rule would have paid off after costs. Each July we refitted the model on past years
> only, bought the top 10% at equal weight, paid 40 bp on what we replaced, and held for a year. The 80th-percentile floor looks best,
> Sharpe 0.53 vs 0.42, but the bootstrap interval for the difference runs from −0.16 to +0.38, 11% of random portfolios did as well, and
> without 2022 every rule trails the benchmark. No edge beyond noise, so we would not allocate to it."

---

## 4. Our recommendation to the committee

- **(b) Can a model pick the winners?** **No**: no model beat the simple average on years it had not seen.
- **(c) Do greener companies earn more?** **Only in Europe from 2021**: plausible but not proven, and an association.
- **(d) Would a rule have paid off after costs?** The rules look better, but the advantage is within noise and comes from one year.

So we advise the committee: **do not allocate capital to an ESG-score or model-based stock selection rule on this evidence**. What
would change our mind (slide 7): the Europe effect holds on the next years of data; a model forecasts better than the simple average
on years it has not seen; a rule beats the benchmark by more than random portfolios of the same size do; and the advantage does not depend on a single year.

The common thread of our advice: **every result is checked against a simple alternative** (naive forecast, zero effect, benchmark and
random portfolios) **and against luck** (CV and a held-out test, Holm and Fama-MacBeth, bootstrap). Each time, the honest answer is
weaker than the first number suggests. Telling the client that clearly, instead of selling the best-looking number, is what good
advice looks like.
