# Power BI DAX Measures — Retail Sales Forecasting

Data is synthetic practice data created by Sarthak Kashyap. Keep the two sales
bases separate in Power BI as well: `transactions` for store / category / SKU
pages, `daily_sales` and `forecast_holdout` for the forecast page. The daily
file's sales run 12.5% higher than the transactions file (₹40.90 cr vs
₹36.35 cr over two years) while margin rupees match — never divide one basis
by the other.

## Measures

```dax
-- Transactions basis (store / category / SKU decisions)
Sales (transactions) = SUM ( transactions[sales] )

Margin % (transactions) =
DIVIDE ( SUM ( transactions[margin] ), SUM ( transactions[sales] ) )

Stockout % =
DIVIDE ( SUM ( transactions[stockout_flag] ), COUNTROWS ( transactions ) )

Avg Transaction Value =
DIVIDE ( SUM ( transactions[sales] ), COUNTROWS ( transactions ) )

Sales per Store =
DIVIDE ( [Sales (transactions)], DISTINCTCOUNT ( transactions[store_id] ) )

-- Daily / forecast basis (chain daily series, 90-day holdout)
Sales (daily file) = SUM ( daily_sales[sales] )

Forecast Sales = SUM ( forecast_holdout[forecast] )

-- Daily MAPE: average of each day's absolute percentage error (11.85%)
Forecast MAPE % =
AVERAGEX (
    forecast_holdout,
    DIVIDE ( ABS ( forecast_holdout[sales] - forecast_holdout[forecast] ),
             forecast_holdout[sales] )
)

-- Bias: mean signed daily error; negative means the forecast ran high (-3.47%)
Forecast Bias % =
AVERAGEX (
    forecast_holdout,
    DIVIDE ( forecast_holdout[sales] - forecast_holdout[forecast],
             forecast_holdout[sales] )
)

Forecast MAE =
AVERAGEX (
    forecast_holdout,
    ABS ( forecast_holdout[sales] - forecast_holdout[forecast] )
)

-- Planning band shown on the dashboard: forecast +/- daily MAPE
Band Low = [Forecast Sales] * 0.8815
Band High = [Forecast Sales] * 1.1185
```

## Build notes

1. Import `data/transactions.csv`, `data/daily_sales.csv`,
   `data/forecast_holdout.csv`, `data/stores.csv` and `data/products.csv`
   (or the matching sheets in `excel/Retail_Sales_Forecasting_Dashboard.xlsx`).
2. Relationships: `transactions[store_id]` → `stores[store_id]`,
   `transactions[product_id]` → `products[product_id]`. Keep `daily_sales`
   and `forecast_holdout` as their own date tables — do not relate their
   sales to the transactions table.
3. Forecast page: line chart of `forecast_holdout[sales]` vs
   `forecast_holdout[forecast]` by date, with `Band Low` / `Band High` as
   the shaded band; cards for MAPE, weekly MAPE (6.1%, computed on full ISO
   weeks — use a week column, not a rolling 7 days), MAE and bias.
4. Store page: league table by store with `Sales per Store` for zones —
   region totals mostly reflect store count, and city/region labels are
   randomly paired in this synthetic set, so label them as such.
5. Slicers: date, category, store. Add a text box on every page:
   "Synthetic practice data — not a real store chain."
