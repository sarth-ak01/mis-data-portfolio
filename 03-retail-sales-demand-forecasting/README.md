# Retail Sales Forecasting — my biggest project

![Retail Sales Forecasting dashboard](charts/dashboard.png)

This is my biggest project: 90,000 transactions, 25 stores, 120 products, two years of data (2024–2025). The data is synthetic — I created it for practice, it is not any real store chain's data.

I wanted to learn end-to-end MIS work: cleaning data, pulling KPIs with SQL, building an Excel dashboard, then forecasting. So I have written it up like a Monday morning briefing — the way you would tell an operations team where to pay attention this week.

## First, a data problem I found myself

While reconciling, I found the two sales numbers do not agree. Add up the transactions and two years of sales come to ₹36.35 crore; the daily file says ₹40.90 crore — 12.5% higher. Margin in rupees is identical in both (₹10.56 crore), and so are transaction and stockout counts. So one file's sales column is on the wrong scale.

That is why I kept the two bases separate: store and SKU decisions use the transactions file, the forecast uses the daily series. I never mix them. I raise this myself in interviews — better to be upfront on day one than to hide a mistake.

## What the data says

- All stores look almost the same — top store ₹1.503 crore, bottom ₹1.386 crore, a ratio of only 1.08. A real chain would not be this flat; that is the synthetic data showing. Even so, store 23 deserves a look: lowest sales and the highest stockout rate (4.32% against a chain average of 3.62%).
- Grocery is the biggest category at 34.1% of sales. Fashion and Beauty carry the best margin (about 30.5% each), Home the weakest at 23.8%.
- The top 20 SKUs bring in 44.2% of sales but only 16.6% of units. So protect availability by value, and plan shelf quantity by units.
- Discounts did not lift units in this data — margin fell from 32.7% at no discount to 15.9% at 20% off, while units per transaction stayed at 3.20. Any discount week has to answer for what the margin bought back.

## The forecast, and my biggest mistake

In the first version I trained and tested on the same data — the result looked great, and it was a lie. Then I held back the last 90 days (3 Oct – 31 Dec 2025) and tested only on those. The honest number: daily MAPE 11.85%, weekly MAPE 6.1% over 12 full ISO weeks. It still beats simple baselines on the same holdout — same weekday last week scores 15.5%, a trailing-28-day average 12.4% — but not by a landslide.

So the forecast is fine for weekly planning, not for an exact daily number. And if there is a festival, a promotion or a store closure, do not trust it at all — none of that exists in the training data. The worst holdout day, 22 Oct 2025, came in at ₹3.58 lakh against a ₹5.80 lakh forecast. That is what an unseen event looks like.

## Files

- `charts/dashboard.png` — the dashboard above (also `dashboard.html`, same design)
- `excel/Retail_Sales_Forecasting_Dashboard.xlsx` — dashboard sheet with native Excel charts, plus data sheets and formulas
- `python/dashboard_forecast.py` — recomputes every number on the dashboard from `data/*.csv`
- `sql/` — KPI, store league and reorder queries
- `powerbi_dax.md` — Power BI measures and build notes
- `store_ops_playbook.md` — the detailed operations playbook

TODO: rebuild the daily file from the transactions so the two sales bases agree. Still pending.

*Correction note (31 Dec 2026): while redesigning the dashboard I recomputed every figure from the CSVs. One number in the playbook was wrong — the top 20 SKUs are 16.6% of units, not 17.8% as previously written. Everything else checked out, including daily MAPE 11.85% and weekly MAPE 6.1% (12 full ISO calendar weeks).*
