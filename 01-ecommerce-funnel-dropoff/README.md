# E-Commerce Funnel Drop-Off Analysis

**Author:** Sarthak Kashyap — MIS Executive / Data Analyst  
**Stack:** SQL, Python (pandas), Excel, Power BI-ready DAX  
**Data:** Synthetic data generated at realistic large-company scale/structure for portfolio demonstration. **Not actual company data.**

## Business problem
Pinpoint where shoppers drop from landing to purchase, quantify revenue lost at cart/checkout, and compare channel/device quality.

## What I built
- SQL schema + analysis queries (`sql/`)
- Python analysis with pandas (`python/analysis.py` — run it to reproduce KPIs)
- Excel dashboard workbook with KPI cards, charts and Power BI-ready tables (`excel/`)
- Multi-panel dashboard image (`charts/dashboard.png`) and interactive-style HTML report (`dashboard.html`)
- Power BI DAX measures (`powerbi_dax.md`)

## Key insights
- Overall purchase conversion is 5.67% from 80,000 sessions; the weakest step is **Add to Cart**, so UX/payment friction there has the highest leverage.
- Abandoned carts represent ₹1.17 cr in potential revenue — recovering even 5% equals ₹5.8 L.
- Best channel: Email (7.25%); weakest: Social (3.77%) — shift budget/testing toward high-intent traffic.
- Mobile drives most sessions but converts below desktop: prioritise mobile checkout speed, guest checkout, UPI/wallet prominence and cart-recovery messages.
- Recommendations: exit-intent offers only on high-value carts, payment-failure retry, address auto-fill, and A/B test checkout steps by device.

## Resume bullet
- Built e-commerce funnel analysis on 80,000 synthetic sessions (SQL/Python/Excel/Power BI DAX), quantifying 5.67% conversion and ₹1.17 cr abandoned-cart revenue with channel/device recommendations.

## How to run
```bash
python python/analysis.py
```
Open `dashboard.html` in a browser and the workbook in `excel/`.
