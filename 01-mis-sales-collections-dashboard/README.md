# MIS Sales & Collections Dashboard

**Personal portfolio project by Sarthak Kashyap — synthetic data, created to demonstrate MIS reporting skills.**

## What it does
Tracks monthly sales vs target, collections and outstanding by region, channel and product category — the core MIS pack a sales/finance team reviews every month.

## KPIs (synthetic dataset, 1,080 rows, Jan–Dec 2025)
| KPI | Value |
|---|---|
| Total Sales | ₹5,43,73,600 |
| Target Achievement | 95.4% |
| Collections | ₹4,22,59,036 (77.7% of sales) |
| Outstanding | ₹1,21,14,564 |

## Files
- `data/MIS_Sales_Collections_Dashboard.xlsx` — Excel workbook: Power BI-ready flat table + Monthly / Region / Channel summary sheets (PivotTable-style summaries; in Excel, Insert → PivotTable on `Data_PowerBI_Ready`, add slicers for Region/Channel)
- `data/sales_collections_synthetic.csv` — same data for Power BI (Get Data → Text/CSV, then build KPI cards + bar/line visuals; DAX measures: `Achievement % = DIVIDE(SUM(Sales),SUM(Target))`, `Collection % = DIVIDE(SUM(Collections),SUM(Sales))`)
- `analysis.py` — Python (pandas + matplotlib) KPI analysis and charts
- `charts/` — monthly sales vs target vs collections, region comparison

![Monthly chart](charts/monthly_sales_target_collections.png)
![Region chart](charts/region_sales_collections.png)

## Skills shown
Advanced Excel (PivotTables, SUMIFS-style summaries, dashboards), Power BI data modelling & DAX measures, Python pandas, KPI design (achievement %, collection %, outstanding ageing logic).

## Resume bullet
> Built an MIS Sales & Collections dashboard (Excel/Power BI-ready data + Python) tracking sales vs target (95.4% achievement), collections (77.7%) and outstanding across regions/channels on a 1,080-row synthetic dataset.
