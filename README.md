# Beyond the First Purchase

**Does a missed delivery date explain why fewer customers buy again?**

Among 70,770 Olist customers with a full 90 days of follow-up, 806 placed another successful order after receiving their first purchase. The repeat rate was **1.168% for deliveries that met the promise and 0.765% for late deliveries**. That works out to about four fewer repeat buyers per 1,000 late deliveries.

The distinction between speed and punctuality matters. An order that arrives in seven days against a five-day promise is late. An order that takes 25 days against a 30-day promise is early. Which experience is more closely associated with a second purchase?

![Repeat purchase rates by delivery duration with 95 percent Wilson intervals](reports/delivery_speed.svg)

[Power BI preview](dashboard/powerbi/Olist_preview.pdf) · [Editable Power BI project](dashboard/powerbi/) · [Offline dashboard](dashboard/Retention.html) · [Review the model](notebooks/06_adjusted_analysis.ipynb) · [Check the SQL](sql/)

Download the HTML file and open it locally to filter by category and delivery quarter. The dashboard shows observed rates. The table below shows how the comparison changes after adjustment.

## What explains the gap?

Each model uses the same 70,770 buyers. The gap is the average fitted repeat rate for delivery by the promised date minus the corresponding rate for late delivery. The odds ratio compares late with timely delivery.

| Logistic regression | Gap in percentage points | Odds ratio for lateness (95% CI) | p-value |
|---|---:|---:|---:|
| Delivery promise alone | 0.403 | 0.65 (0.47–0.90) | 0.0095 |
| Add category, buyer state, shipping route, quarter, basket size, value and freight share | 0.366 | 0.68 (0.49–0.95) | 0.0227 |
| Also account for actual delivery time | 0.131 | 0.88 (0.61–1.28) | 0.514 |

At similar waiting times, the evidence for an additional penalty from missing the promise was inconclusive. **Doubling the wait was associated with 15.3% lower odds of returning** (95% CI for the odds ratio 0.77–0.93). The fastest group had no late deliveries, so the model has limited direct comparisons at short waits. Longer waits also leave more purchases outside the post-delivery window.

**Decision.** Pilot faster dispatch while keeping prices and delivery promises unchanged. Randomly assign customers at checkout and measure successful second orders from a common starting time. Monitor cancellations, fulfillment costs and service levels for both groups. The historical gap alone cannot tell us how many extra purchases this would generate.

## What customers bought next

Of 68,989 buyers whose first basket had one known category, 784 returned. On their first repeat purchase, 384 stayed entirely in the same category, 384 switched entirely, nine did both and seven had incomplete labels. Only 162 bought an identical product again. A test comparing related items with recommendations from other categories could establish which approach generates more orders.

| Question | Evidence |
|---|---|
| Could category mix explain the delivery gap? | Across the 15 largest categories, standardizing the mix changed the gap from 0.475 to 0.488 percentage points. Only 28 late buyers returned in this subset. |
| Did review scores distinguish repeat buyers? | Among buyers still eligible on day seven, 0.982% of satisfied and 0.839% of dissatisfied customers returned by day 90 (p = 0.286). Missing reviews were much more common for late deliveries. |
| How much did returning orders contribute? | Across 94,346 delivered orders placed through the cutoff, repeat orders accounted for R$241,284.62 of R$12.97 million in merchandise value (1.86%). This measure allows older customers more time to return. |
| Would faster dispatch pay for itself? | An illustrative gain of 0.10 percentage points across 70,770 buyers implies about 71 extra repeat buyers and R$9,223 of merchandise. At an assumed 15% contribution margin, the break-even spend is roughly R$1,384. No experiment has run. |

## Measurement

The source is the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). The analysis uses the first observed delivered purchase. Orders placed at the same timestamp form a single occasion. The last delivery in that occasion starts the clock. A repeat is a new order placed strictly after delivery and within 90 days that ultimately reached delivered status.

Of 93,358 buyers with a delivered order, eight lacked usable timing. The August 15, 2018 cutoff avoids a sharp decline in recorded orders near the end of the dataset. Requiring 90 complete days leaves 70,770 buyers. The sales analysis retains the eight orders with missing delivery times and marks their timing as unclear. Merchandise value excludes freight and does not measure platform earnings.

## Analysis files

| Notebook | Main question |
|---|---|
| [01 · Retention cohort](notebooks/01_retention_cohort.ipynb) | Who had enough time to return, and when were reviews available? |
| [02 · Product mix](notebooks/02_product_mix.ipynb) | Does the delivery gap persist within categories? |
| [03 · Repeat purchases](notebooks/03_repeat_purchase_behaviour.ipynb) | Did customers buy the same product or switch categories? |
| [04 · Order characteristics](notebooks/04_order_characteristics.ipynb) | How do speed, geography, spending and payment groups compare? |
| [05 · Cohorts and sales](notebooks/05_cohorts_and_sales.ipynb) | How do repeat rates vary by month, and how much did repeat orders contribute? |
| [06 · Adjusted analysis](notebooks/06_adjusted_analysis.ipynb) | Does missing the promise matter at comparable delivery speeds? |
| [07 · SQL validation](notebooks/07_sql_validation.ipynb) | Do independent SQL calculations reproduce the Python results? |
| [08 · Experiment design](notebooks/08_experiment_design.ipynb) | What would a pilot cost and how much traffic would it need? |

## Reproduce the results

1. Use Python 3.12 in a fresh virtual environment. From the project root run `python -m pip install -r requirements.txt`.
2. Follow the [data setup](data/README.md). The original CSVs and customer-level outputs stay local.
3. Run `python run_analysis.py` or open JupyterLab and run notebooks 01–08 in order, each in a fresh kernel. Saved notebooks omit output cells to keep individual records out of version control.
4. Compare the [aggregate results](reports/retention/) with the published tables. Notebook 07 checks every buyer’s repeat and delivery flags, 20 monthly cohorts and total order value. The SQL targets MySQL 8 and was tested in SQLite with a compatible time function. Native MySQL execution remains unverified.
5. Notebook 08 rebuilds the HTML dashboard. The [four-page Power BI project](dashboard/powerbi/README.md) includes an embedded aggregate snapshot. Run `python dashboard/powerbi/refresh_snapshot.py` to regenerate it. Report schemas and data totals were checked. Power BI Desktop execution remains unverified.
