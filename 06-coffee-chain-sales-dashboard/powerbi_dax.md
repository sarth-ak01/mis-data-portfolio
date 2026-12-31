# Power BI build — Coffee Chain Sales Dashboard (synthetic data)

## DAX measures (paste into a `_Measures` table)
```dax
Total Sales = SUM ( Sales[sales_inr] )

Total Quantity = SUM ( Sales[quantity] )

Transactions = COUNTROWS ( Sales )

Avg Order Value = DIVIDE ( [Total Sales], [Transactions] )

Total Profit = SUM ( Sales[profit_inr] )

Profit Margin % = DIVIDE ( [Total Profit], [Total Sales] )

Avg Items per Txn = DIVIDE ( [Total Quantity], [Transactions] )

Sales Share % =
DIVIDE (
    [Total Sales],
    CALCULATE ( [Total Sales], ALLSELECTED ( Sales ) )
)

MoM Sales % =
VAR PrevMonth =
    CALCULATE ( [Total Sales], DATEADD ( 'Date'[Date], -1, MONTH ) )
RETURN
    DIVIDE ( [Total Sales] - PrevMonth, PrevMonth )

YTD Sales = TOTALYTD ( [Total Sales], 'Date'[Date] )

Top Product Sales =
MAXX ( VALUES ( Sales[product] ), [Total Sales] )
```

## Power BI Desktop steps (≈20 minutes)
1. **Get data:** Home → Get Data → Text/CSV → `data/coffee_chain_sales_synthetic.csv`
   → Transform Data. Rename the table to `Sales`.
2. **Clean (Power Query):** set types — `date` = Date, `quantity` = Whole Number,
   `sales_inr / cost_inr / profit_inr / unit_price_inr` = Decimal Number,
   `discount_pct` = Whole Number. Close & Apply.
3. **Date table:** Modeling → New Table →
   `Date = CALENDAR ( DATE ( 2025, 1, 1 ), DATE ( 2025, 12, 31 ) )`
   Add columns: `Month = FORMAT ( 'Date'[Date], "mmm yyyy" )`,
   `MonthNo = MONTH ( 'Date'[Date] )` (sort Month by MonthNo),
   `Year = YEAR ( 'Date'[Date] )`. Mark as date table; relate `Date[Date]` → `Sales[date]`.
4. **Measures:** create the `_Measures` table (Enter Data, one dummy column) and add
   every DAX measure above. Format: Total Sales/Profit = ₹#,##0, Margin/Share/MoM = %.
5. **Theme:** View → Themes → Customize: background cream `#F5EFE6`, first colour
   deep green `#1B4332`, accent gold `#C9A227`. Title textbox:
   "Coffee Chain Sales Dashboard — SYNTHETIC practice data".
6. **KPI cards (top row):** Card visuals for Total Sales, Total Quantity,
   Transactions, Avg Order Value, Profit Margin %.
7. **Visuals:**
   - Line chart — Axis: `Date[Month]`, Values: `[Total Sales]` (monthly trend)
   - Clustered column — Axis: `Sales[category]`, Values: `[Total Sales]`
   - Bar chart — Axis: `Sales[state]`, Values: `[Total Sales]` (sort descending)
   - Donut — Legend: `Sales[customer_gender]`, Values: `[Total Sales]`, labels = %
   - Table — `Sales[product]`, `[Total Sales]`, `[Sales Share %]` (top products)
8. **Slicers (left rail):** `Sales[category]`, `Sales[state]`,
   `Sales[customer_gender]`, `Sales[channel]`, `Date[Month]`.
   Format → Slicer settings: multi-select on, search on for State.
9. **Check:** clear all slicers — cards must read Total Sales ₹71,56,900,
   Quantity 32,219, Transactions 20,981, AOV ₹341, Margin 53.7%.
   If they don't, re-check types/relationships before publishing anything.
10. **Save** as `Coffee_Chain_Sales_Dashboard.pbix` next to this file.
    Publishing to Power BI Service / sharing a public link needs Sarthak's approval.
