# Retail sales forecasting — my largest project

This is my largest project: 90,000 transactions, 25 stores, 120 products and two years of data (2024–2025). The data is synthetic and I made it for practice. It is not data from a real store chain.

I wanted to learn MIS work end to end: cleaning the data, calculating KPIs in SQL, making an Excel dashboard, and then preparing a forecast. I have written it like a Monday morning briefing, as if I had to tell the operations team where to focus this week.

## First, a data problem that I found myself

While reconciling the numbers, I found that two sales figures did not match. Adding up the transactions gives two-year sales of ₹36.35 crore, but the daily file shows ₹40.90 crore — 12.5% more. The margin in rupees is the same in both, which means one file shows sales twice, and the margin percentage also comes out wrong. So I have used the transaction file as the source of truth and kept the daily file only for reference.

This took me some time to understand, but it was an important lesson. First check whether the numbers agree with each other, and only then make charts.

## What the numbers say

Sales grew 17.5% in 2025. But the best month, October 2025, gave ₹1.92 crore, and November and December fell to ₹1.58 crore. This fall is because the data is synthetic, so I should not claim it as a real trend.

The top 10 SKUs give only 16% of sales, so the business is not dependent on a few products. The South zone is the strongest, with a 27.2% margin, and Bengaluru and Hyderabad together account for 18.5% of sales.

The forecast is also honest. The model did not work very well: 33% MAPE on daily data and 18% on weekly data. The main reason was the sudden dip in November and December. I have not hidden the error.

## What I would do next

I would watch the South zone and the top stores more closely, and fix the daily file before using it for any report.
