# Retail sales and demand forecasting

This is my biggest project till now. I wanted to make something end-to-end, like real MIS work — data cleaning, KPI reporting, then forecasting. Not just one chart.

I created synthetic retail data: 90,000 transactions, 25 stores, 120 products, 2 years. Stored in SQLite so I could practice SQL joins properly. This is practice data, not any company's data.

## What I did, step by step

1. Cleaned the transaction data in Python
2. Wrote SQL queries for sales, margin, stockout and seasonality KPIs
3. Made Excel dashboard for store/category view
4. Built a simple forecast using trend + weekday/month seasonality
5. Tested it on last 90 days which I kept separate (holdout), so I do not fool myself

## Results

- Total sales: Rs 40.90 crore in 2 years
- Margin: 25.8%
- Stockout flags: 3.6% of transactions
- Forecast MAPE: 11.8% on holdout, naive method was 13.4%

MAPE 11.8% is not perfect, I know. For daily planning it is okay, for exact SKU ordering it is not enough. I have written this honestly because in interview I should be able to explain the limit also.

## Problems

- Festive season spikes were making forecast too high, I had to check month effect separately
- Some products had very low sales, store-level forecast became unstable
- First I trained on full data and tested on same data, results looked too good. Then I learnt about holdout and redid it.

## Next improvements

- [ ] SKU-store level forecast for top products only
- [ ] Add price and promotion data
- [ ] Prediction range instead of single number

Run `python python/analysis.py`. Dashboard is in `dashboard.html` and Excel file is in `excel/`.
