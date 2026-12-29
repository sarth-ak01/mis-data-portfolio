# Python Sales Forecasting & KPI Alert System

Personal portfolio project by **Sarthak Kashyap** — synthetic data, clearly labelled. Python (pandas, NumPy, matplotlib).

## What it does
- Loads daily sales CSV (365 days, 2025; same format works for a web/CSV export)
- Moving averages (7/28-day), linear-trend + weekday-seasonality **30-day forecast**
- **KPI alerts:** achievement <90% of target, day-on-day drop >20%, returns spike >50
- Outputs forecast + alert CSVs ready for Excel/Power BI/email alerting

## Results (synthetic)
- Total sales **₹82,287,787**, avg daily **₹225,445**
- Next-30-day forecast total **₹7,322,256**
- KPI alerts generated: **206**

## Files
- `forecast_and_alerts.py` — verified by running: `python forecast_and_alerts.py`
- `data/daily_sales_synthetic.csv`, `data/kpi_summary.json`
- `output/forecast_next_30_days.csv`, `output/kpi_alerts.csv`
- `charts/sales_forecast.png`, `charts/kpi_alerts.png`

## Resume bullet (truthful)
- Built a Python (pandas/NumPy) sales-forecasting and KPI-alert tool on 365 days of synthetic daily sales data, generating a 30-day trend/seasonality forecast and automated low-achievement, sharp-drop and returns-spike alerts.
