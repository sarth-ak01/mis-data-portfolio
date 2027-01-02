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

## Update, 2 Jan 2027 — are the big SKUs also the jumpy ones?

I expected the A-class SKUs to need their own forecast because their demand would be more unstable. That was my assumption, and it was wrong on this data.

I split the 120 SKUs two ways: ABC by sales value, and XYZ by how much weekly units jump around (CV of weekly units, 105 weeks, zero-sale weeks counted as zero). The result is almost boring, which is exactly the point:

- A is 47 SKUs and 70.2% of sales, but only 38.8% of units. C is 36 SKUs, 9.8% of sales and still 30.1% of units.
- Median units per SKU are nearly identical in all three classes — 2,397 in A, 2,398 in B, 2,393 in C. What changes is price: median ₹1,911 in A against ₹470 in C. Sales and unit price move together almost perfectly (correlation 0.998); sales and units barely move together at all (0.024).
- Demand stability is the same everywhere too. Median CV is 0.410 in A, 0.411 in B and 0.417 in C, and 119 of 120 SKUs land in X (CV below 0.5). The only exception is SKU 69, a Grocery item at CV 0.515 — just over the line, not a crisis.

So on this data, "A-class" means expensive, not fast-selling and not unstable. My decision from this: protect A-class availability because one missed unit costs more rupees, but do not build separate volatile-demand safety stock or a special forecast for them — the quantity pattern is the same as every other SKU. A pooled weekly forecast plus value-based availability checks is enough here.

One honest limit: a real chain would not look like this. Real A items usually do sell faster, and slow C items often have lumpy, zero-heavy weeks. My synthetic generator gave every SKU similar unit demand, so this check also tells me where my practice data is too neat. In a real MIS job I would rerun the same ABC-XYZ before trusting any reorder rule. Script: `python/abc_xyz_check.py`, query: `sql/03_abc_xyz.sql`, output: `data/abc_xyz.csv`.

## Files

- `charts/dashboard.png` — the dashboard above (also `dashboard.html`, same design)
- `excel/Retail_Sales_Forecasting_Dashboard.xlsx` — dashboard sheet with native Excel charts, plus data sheets and formulas
- `python/dashboard_forecast.py` — recomputes every number on the dashboard from `data/*.csv`
- `sql/` — KPI, store league and reorder queries
- `powerbi_dax.md` — Power BI measures and build notes
- `store_ops_playbook.md` — the detailed operations playbook

TODO: rebuild the daily file from the transactions so the two sales bases agree. Still pending.

*Correction note (31 Dec 2026): while redesigning the dashboard I recomputed every figure from the CSVs. One number in the playbook was wrong — the top 20 SKUs are 16.6% of units, not 17.8% as previously written. Everything else checked out, including daily MAPE 11.85% and weekly MAPE 6.1% (12 full ISO calendar weeks).*
