# Zippto Night Owl dataset (v1.1)

India AI Open, Round 2, Data Analyst (Build).

- `orders.csv`: about 340,000 raw order rows over 16 weeks (from 3 August 2026), with promo codes, delivery fees, promised and delivered minutes, refunds (negative rows, status REFUNDED) and real-world mess: duplicates, city spellings, UTC and IST timestamps mixed (`source_system`), test orders.
- `customers.csv`, `stores.csv`, `riders.csv`: dimensions.
- `experiment_assignment.csv`: each customer's group (`free_delivery` or `control`) for the night free-delivery experiment.
- `cost_sheet.json`, `cost_rider_by_hour.csv`: margin, packaging, night store and rider costs.
- `questions.md`: the 12 business questions and the definitions to use.

v1.1 adds `questions.md` and this README. The data files are unchanged from v1.
# Zippto Night Owl: Night-Time Delivery Business Analysis

### Business Analytics | Data Analysis | Experimentation | Unit Economics | Forecasting | Interactive Dashboard

## 1. Project Overview

Zippto is a 10-minute grocery delivery platform that introduced night-time delivery services between midnight and 4:00 AM.

The objective of this project is to evaluate the business performance of its night-time delivery operations, understand customer behaviour, measure the impact of a free-delivery experiment, and determine whether the service is financially sustainable.

This project uses 16 weeks of operational data to develop data-driven business recommendations.

## 2. Business Objectives

- Evaluate night-time versus daytime delivery performance.
- Analyse revenue, costs, and contribution margin.
- Identify cities with poor night-time unit economics.
- Measure customer retention and repeat-order behaviour.
- Evaluate the impact of free delivery through an experiment.
- Forecast future night-time order demand.
- Build an interactive business intelligence dashboard.
- Provide actionable recommendations for business stakeholders.

## 3. Tools and Technologies

| Category | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualisation | Matplotlib, Seaborn |
| Statistics | SciPy, Statistical Testing |
| Forecasting | Statsmodels |
| Dashboard | Streamlit |
| Development | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

## 4. Project Methodology

### M1 – Data Quality and Cleaning
- Identified and removed duplicate order records.
- Excluded test orders and non-delivered transactions from delivered-order analysis.
- Standardised inconsistent city names.
- Converted UTC timestamps to Indian Standard Time.
- Matched refund records with their original orders.
- Prepared a cleaned dataset for business analysis.

### M2 – Unit Economics
Developed a contribution margin framework to evaluate delivery profitability.

**Net Revenue:**

`0.22 × (GMV - Discount) + Delivery Fee`

**Variable Contribution Margin:**

`Net Revenue - Rider Cost - Packaging Cost`

**Full Contribution Margin:**

`Variable Contribution Margin - Allocated Night Store Costs`

The analysis accounts for eligible store-night fixed costs, including store-nights with zero orders.

### M3 – Business Questions
Answered 12 business questions covering:
- Order volume and net GMV.
- Night-time order share.
- Average order value.
- On-time delivery performance.
- Contribution margin.
- City-level profitability.
- Repeat customer behaviour.
- Refund rates.
- Data quality.
- Experiment performance.

### M4 – Experiment Analysis
Evaluated the free-delivery experiment using:
- Randomisation balance.
- Customer ordering frequency.
- Conversion and average order value.
- Contribution margin.
- Statistical significance.
- Confidence intervals.
- Weekly performance and novelty effects.

### M5 – Interactive Dashboard
Developed a Streamlit dashboard with:
- KPI summaries.
- City-level performance.
- Day versus night comparisons.
- Weekly trends.
- Experiment-group filters.
- Contribution margin analysis.
- Order-level drill-down.
- CSV export.

### M6 – CFO Business Memo
Prepared a business recommendation report containing key findings, financial risks, experiment insights, and strategic recommendations.

### M7 – AI Judgment
Documented how AI supported the analytical workflow, how its outputs were validated, and where human judgment was necessary.

## 5. Key Business Findings

| Metric | Result |
|---|---:|
| Cleaned delivered orders | 316,981 |
| Night-time order share | 16.89% |
| Night-time AOV | ₹475.08 |
| Daytime AOV | ₹575.30 |
| Night-time on-time delivery | 80.31% |
| Daytime on-time delivery | 66.58% |
| Night-time repeat rate | 85.72% |
| Night-time refund rate | 2.72% |
| Daytime refund rate | 1.83% |
| Daytime contribution margin/order | ₹97.17 |
| Night-time full contribution margin/order | -₹22.78 |

### City-Level Insight

Hyderabad recorded the lowest night-time contribution margin per order at approximately -₹53.96.

Gurugram recorded the largest total night-time contribution loss.

### Experiment Insight

The free-delivery group recorded approximately 14.85% higher night-time orders per assigned customer than the control group.

The result was statistically significant, although weekly performance indicated that the initial effect declined over time.

## 6. Bonus Analyses

### Bonus 1 – Daytime Behaviour of Night Users
Compared daytime ordering behaviour between customers who placed night-time orders and those who did not.

### Bonus 2 – Four-Week Night Demand Forecast
Developed a time-series forecasting model using historical night-time order data to estimate future demand.

### Bonus 3 – Ask the Data
Developed an AI-assisted interface to help users explore business data and obtain analytical insights.

## 7. Business Recommendations

1. Avoid scaling night-time operations without improving unit economics.
2. Prioritise city-level profitability improvements.
3. Investigate rider and store operating costs in Hyderabad and Gurugram.
4. Use targeted promotions instead of relying entirely on free delivery.
5. Monitor repeat ordering, contribution margin, and customer retention together.
6. Validate demand forecasts against actual operational performance.

## 8. Project Deliverables

- Data cleaning and analysis notebooks.
- Business question analysis.
- Unit economics calculations.
- Experiment analysis.
- Interactive Streamlit dashboard.
- CFO recommendation memo.
- AI judgment report.
- Bonus business analyses.
- Forecast outputs and visualisations.

## 9. Project Links

**Live Dashboard:**zippto-night-owl-ghldurga.streamlit.app/

**GitHub Repository:**github.com/GHLDurga/zippto-night-owl-dashboard

## 10. Conclusion

This project demonstrates an end-to-end business analytics workflow, from data cleaning and exploratory analysis to unit economics, experimentation, forecasting, dashboard development, and strategic decision-making.

The analysis highlights an important business distinction: increasing order volume does not necessarily mean increasing profitability.

The final recommendation is to optimise night-time operations at the city and unit-economics levels before considering wider expansion.