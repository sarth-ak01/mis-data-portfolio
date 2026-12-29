# Customer Churn & Retention (RFM / Cohort Analysis)

**Author:** Sarthak Kashyap — MIS Executive / Data Analyst  
**Stack:** SQL (CTEs, NTILE window functions), Python, Excel, Power BI-ready DAX  
**Data:** Synthetic data generated at realistic large-company scale/structure for portfolio demonstration. **Not actual company data.**

## Business problem
Separate loyal repeat buyers from at-risk segments and measure cohort retention to target CRM spend.

## What I built
- SQL schema + analysis queries (`sql/`)
- Python analysis with pandas (`python/analysis.py` — run it to reproduce KPIs)
- Excel dashboard workbook with KPI cards, charts and Power BI-ready tables (`excel/`)
- Multi-panel dashboard image (`charts/dashboard.png`) and interactive-style HTML report (`dashboard.html`)
- Power BI DAX measures (`powerbi_dax.md`)

## Key insights
- Champions are 25.2% of customers but drive a disproportionate revenue share — protect with early access/loyalty, not blanket discounts.
- 3,600 customers are At Risk/Dormant with ₹1.93 cr historic spend: win-back should target At Risk first (recent enough, high frequency).
- Cohort heatmap shows retention decay by signup month; compare month-1 and month-3 retention to judge onboarding quality, not just acquisition volume.
- Use RFM in CRM: Champions→referral/VIP, Loyal→cross-sell, New→second-order nudge within 30 days, At Risk→personalised offer, Dormant→low-cost reactivation only.
- Caveat: RFM is behavioural, not causal; validate with campaign holdouts before scaling spend.

## Resume bullet
- Segmented 9,000 synthetic customers with RFM/cohort analysis (SQL CTEs + window functions, Python, Excel dashboard), identifying 3,600 at-risk/dormant customers for targeted win-back.

## How to run
```bash
python python/analysis.py
```
Open `dashboard.html` in a browser and the workbook in `excel/`.
