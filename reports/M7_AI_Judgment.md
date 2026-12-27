# M7 – AI Judgment

## 1. Where AI Helped

AI tools were used as productivity assistants throughout the Zippto Night Owl project.

The main areas where AI helped were:

**Data Cleaning**
- Helped identify data-quality issues such as duplicate rows, inconsistent city names, mixed UTC and IST timestamps, refund records and test orders.
- Suggested Python and Pandas techniques for cleaning and transforming the dataset.

**Data Analysis**
- Assisted in writing Python code to calculate GMV, AOV, order frequency, repeat rates, on-time delivery and contribution margins.
- Helped structure the experiment analysis and statistical tests.

**Forecasting**
- Assisted in implementing a time-series forecasting approach for predicting night demand over four weeks.
- Helped organise forecast outputs and validation visualisations.

**Dashboard Development**
- Helped develop the Streamlit dashboard, including filters, KPI cards, charts and data tables.
- Assisted in developing the Ask the Data chat feature.

**Business Communication**
- Helped organise analytical findings into a CFO memo, business recommendations and project documentation.

## 2. How AI Outputs Were Checked

AI-generated code and explanations were not accepted without verification.

The following checks were performed:

- Compared row counts before and after cleaning.
- Checked duplicate removal and city standardisation.
- Verified timestamp conversion and night-hour classification.
- Compared financial calculations with the original cost assumptions.
- Checked experiment group sizes and pre-experiment balance.
- Reviewed statistical test results, confidence intervals and p-values.
- Compared dashboard outputs with the underlying analysis results.
- Verified that the final business recommendations were supported by the calculated results.

The analysis was also checked by examining intermediate DataFrames and printed outputs rather than relying only on final results.

## 3. One Example of an AI Mistake

During contribution margin analysis, AI-generated code assumed that a `store_cost` column already existed in the dataset.

When the code was executed, it produced a `KeyError` because that column was not available.

Instead of accepting the assumption, the data structure and cost sheet were checked.

The correct calculation required allocating night store costs using:
- Number of eligible night-enabled stores.
- Number of eligible store-nights.
- Fixed cost of ₹2,300 per store-night.

The store cost was then calculated separately and included in the full contribution margin calculation.

This correction was important because ignoring fixed store costs would have overstated the profitability of night operations.

## 4. Limitations of AI Assistance

AI-generated code can contain incorrect assumptions, calculation errors or incomplete business logic.

AI can also produce convincing explanations even when the underlying analysis is incorrect.

Therefore, human review, understanding of business assumptions and verification against actual data remain necessary.

## 5. Personal Learning

This project demonstrated that AI is useful for accelerating data analysis, coding, debugging and documentation.

However, the analyst remains responsible for understanding the dataset, validating calculations and making evidence-based business decisions.

AI was used as an assistant, not as a replacement for analytical judgement.