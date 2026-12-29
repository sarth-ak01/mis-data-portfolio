# E-commerce funnel — where are people dropping?

I always wondered why so many people add things to cart and then just leave. In my MIS work I mostly see final sales numbers, not the full journey. So I made this project to understand the funnel properly.

Data is synthetic, made by me for practice. 80,000 sessions, one year, different channels and devices. Not real company data.

## What I checked

Landing -> product view -> add to cart -> checkout -> purchase

Main numbers I got:
- Purchase conversion: 5.67%
- Revenue: about Rs 1.10 crore
- Cart value left behind: about Rs 1.17 crore. This number surprised me, it is more than the actual revenue.
- Email traffic converted best (7.25%), social was weakest (3.77%)
- Mobile had most sessions but conversion was lower than desktop

My simple conclusion: fixing mobile checkout and cart recovery will help more than only bringing more traffic.

## Tools I used

SQL for funnel queries, Python (pandas) for cleaning and checking, Excel for the dashboard, and I also wrote Power BI DAX measures in `powerbi_dax.md` for practice.

## Problems I faced

First my funnel counts were wrong because I was counting sessions and users in the same column. I fixed it after checking the totals manually in Excel. Also channel names had spelling differences, so I cleaned them in Python before grouping.

## What I learned

- Conversion % alone is not enough, revenue lost is also important
- Device-wise checking is very important, overall number hides mobile problem
- Window functions in SQL are useful for step-wise comparison

## Next I want to improve

- [ ] Add payment failure reason
- [ ] Try a small A/B test type comparison
- [ ] Make Power BI file properly, right now DAX only

Run: `python python/analysis.py`
