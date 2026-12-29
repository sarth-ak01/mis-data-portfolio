# Where does the funnel leak? An e-commerce drop-off study

In my MIS work I usually see the final sales number, not the journey behind it. This project was my way of following that journey end to end — especially the people who add something to the cart and then simply leave.

> **Data note:** synthetic data created by me for practice — 80,000 sessions over one year, across channels and devices. Not real company data.

## The journey I tracked

`Landing -> product view -> add to cart -> checkout -> purchase`

## Headline numbers

| Measure | Result |
| --- | --- |
| Purchase conversion | 5.67% |
| Revenue | about Rs 1.10 crore |
| Cart value left behind | about Rs 1.17 crore |
| Best-converting channel | Email (7.25%) |
| Weakest channel | Social (3.77%) |
| Mobile vs desktop | Mobile brought the most sessions, but converted lower than desktop |

The figure that surprised me most: the cart value left behind (about Rs 1.17 crore) is larger than the revenue actually earned.

## My takeaway

Fixing mobile checkout and cart recovery should help more than simply bringing in more traffic.

## How I built it

- **SQL** — funnel queries, including window functions for step-wise comparison
- **Python (pandas)** — cleaning and checking
- **Excel** — the dashboard
- **Power BI** — DAX measures written for practice in `powerbi_dax.md`

## A mistake worth mentioning

My first funnel counts were wrong because I was counting sessions and users in the same column. I caught it by checking the totals manually in Excel. Channel names also had spelling differences, so I cleaned them in Python before grouping.

## What stayed with me

- Conversion % on its own is not enough — revenue lost matters too.
- Device-wise checking is essential; the overall number hides the mobile problem.
- Window functions in SQL are genuinely useful for step-wise comparison.

## Still on my list

- [ ] Add payment failure reason
- [ ] Try a small A/B test type comparison
- [ ] Make Power BI file properly, right now DAX only

Run: `python python/analysis.py`
