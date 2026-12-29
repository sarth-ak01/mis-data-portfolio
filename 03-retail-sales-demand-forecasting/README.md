# Retail forecasting — work log

My biggest project so far. The aim was something end to end, like real MIS work: clean the data, report the KPIs, then forecast. Not just one chart.

**Dataset (synthetic, made by me):** 90,000 transactions, 25 stores, 120 products, 2 years. Stored in SQLite so I could practise SQL joins properly. Practice data — not any company's data.

---

**Stage 1 — Cleaning.** Transaction data cleaned in Python.

**Stage 2 — KPI queries.** SQL for sales, margin, stockout and seasonality KPIs.

**Stage 3 — Dashboard.** Excel view by store and category.

**Stage 4 — Forecast.** A simple model using trend + weekday/month seasonality.

**Stage 5 — Honest test.** Checked on the last 90 days, kept separate as a holdout, so I do not fool myself.

---

### What came out

- Total sales: **Rs 40.90 crore** in 2 years
- Margin: **25.8%**
- Stockout flags: **3.6%** of transactions
- Forecast MAPE: **11.8%** on holdout (naive method was 13.4%)

MAPE 11.8% is not perfect, I know. For daily planning it is okay; for exact SKU ordering it is not enough. I have written this honestly because in an interview I should be able to explain the limit also.

### Bumps along the way

- Festive-season spikes were making the forecast too high, so I had to check the month effect separately.
- Some products had very low sales, and the store-level forecast became unstable.
- First I trained on the full data and tested on the same data — results looked too good. Then I learnt about holdout and redid it.

### Next on the list

- [ ] SKU-store level forecast for top products only
- [ ] Add price and promotion data
- [ ] Prediction range instead of a single number
