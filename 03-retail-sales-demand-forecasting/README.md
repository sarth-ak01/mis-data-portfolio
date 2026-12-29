# End-to-End Retail Sales & Demand Forecasting

**Author:** Sarthak Kashyap — MIS Executive / Data Analyst  
**Stack:** SQLite, SQL, Python, Excel, Power BI-ready DAX  
**Data:** Synthetic data generated at realistic large-company scale/structure for portfolio demonstration. **Not actual company data.**

## Business problem
Clean multi-table retail data, build margin/stockout/seasonality KPIs, and evaluate a demand forecast on a true holdout window.

## What I built
- SQL schema + analysis queries (`sql/`)
- Python analysis with pandas (`python/analysis.py` — run it to reproduce KPIs)
- Excel dashboard workbook with KPI cards, charts and Power BI-ready tables (`excel/`)
- Multi-panel dashboard image (`charts/dashboard.png`) and interactive-style HTML report (`dashboard.html`)
- Power BI DAX measures (`powerbi_dax.md`)

## Key insights
- Forecast beats naive baseline on 90-day holdout: MAPE 11.8% vs 13.4%, MAE ₹65,030/day — good enough for staffing/inventory planning bands, not exact SKU orders.
- Top category Grocery contributes ₹12.41 cr; margin leaders differ from sales leaders, so promotions should protect margin %.
- Stockout flags affect 3.6% of transactions — link forecast to replenishment for high-velocity SKUs before festive peaks.
- Seasonality (annual + weekday) is material: plan inventory and rosters by month/weekday, and re-train monthly with rolling holdout.
- Next step: SKU-store level forecast with price/promotion features and prediction intervals.

## Resume bullet
- Built retail forecasting pipeline on 90,000 synthetic transactions (SQLite/SQL/Python/Excel), achieving 11.8% MAPE on a 90-day holdout vs 13.4% naive baseline.

## How to run
```bash
python python/analysis.py
```
Open `dashboard.html` in a browser and the workbook in `excel/`.
