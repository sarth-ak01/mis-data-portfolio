# Customer churn and RFM — my practice project

This one I made because in interviews people ask, "how will you find customers who may leave?" I did not have a good answer earlier. So I learnt RFM and cohort analysis and built this.

Synthetic data again — 9,000 customers and 65,485 transactions made by me. No real customer data.

## My approach

First I did RFM in SQL. Recency, frequency, monetary. I used CTEs and NTILE() for scoring. Then in Python I checked the segments, and in Excel I made the dashboard.

Segments I got:
- Champions: 2,265 customers
- At-risk + dormant: 3,600 customers, with about Rs 1.93 crore old spend

Then I made a cohort table — customers grouped by the month they started, and I checked how many came back in month 1, month 2 and so on.

## Honest notes

Cohort part took me the most time. My first heatmap was wrong because I was dividing by total customers instead of that month's cohort size. After fixing, retention drop became clear.

Also one learning: RFM only shows behaviour. It does not prove why a customer left. For a real company I would test offers on a small group first.

## What I would do with this in a job

Champions ko discount dene ki jagah early access / referral. At-risk customers ko pehle win-back offer. Dormant par zyada paisa waste nahi karna chahiye. (Writing some notes in Hinglish because that is how I think while working.)

## TODO

- [ ] Add churn prediction simple model later
- [ ] Month-wise segment movement chart
- [ ] Clean the Excel dashboard colours a bit

Files: `sql/01_rfm_cohort.sql`, `python/analysis.py`, Excel dashboard in `excel/`, open `dashboard.html` to see summary.
