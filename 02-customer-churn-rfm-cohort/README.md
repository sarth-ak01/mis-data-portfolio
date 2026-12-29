# "How will you find customers who may leave?"

That interview question is where this project started. I did not have a good answer, so I learnt RFM and cohort analysis and built this to practise.

_Synthetic data again — 9,000 customers and 65,485 transactions made by me. No real customer data._

### How did I score customers?

In SQL, using recency, frequency and monetary value, with CTEs and `NTILE()` for scoring. Then I checked the segments in Python and built the dashboard in Excel.

### Who came out where?

- **Champions:** 2,265 customers
- **At-risk + dormant:** 3,600 customers, with about Rs 1.93 crore old spend

After that I made a cohort table — customers grouped by the month they started — and checked how many came back in month 1, month 2 and so on.

### What went wrong?

The cohort part took me the most time. My first heatmap was wrong because I was dividing by total customers instead of that month's cohort size. After fixing it, the retention drop became clear.

One more learning: RFM only shows behaviour. It does not prove why a customer left. For a real company I would test offers on a small group first.

### If this were my job

Champions ko discount dene ki jagah early access / referral. At-risk customers ko pehle win-back offer. Dormant par zyada paisa waste nahi karna chahiye. (Writing some notes in Hinglish because that is how I think while working.)

### Later, maybe

- [ ] Add churn prediction simple model later
- [ ] Month-wise segment movement chart
- [ ] Clean the Excel dashboard colours a bit

Files: `sql/01_rfm_cohort.sql`, `python/analysis.py`, Excel dashboard in `excel/`, open `dashboard.html` to see summary.
