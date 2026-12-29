# Credit risk & fraud audit — audit memo

**Subject:** Why simple accuracy can mislead in loan default checking
**Background:** Finance background hai mera, isliye loan default wala topic mujhe interesting laga. I made this to understand how banks check risk.
**Data:** Fully synthetic — 30,000 loans made by me. Not real bank data, and I have not worked in a bank. This is only my learning project.

## Findings

**1. The base rate is the trap.** Default rate is 12.1%, so most loans are good — a class imbalance problem.

**2. The threshold has an operations cost.** At a review threshold of 0.20, precision is 31.3% and recall is 49.6%. Many flagged cases will still be good customers, so the operations team par load badhega.

**3. Fraud flags are few.** 113 fraud flags came, a very small number. These should go for manual checking, not automatic rejection.

**4. Score is not the whole story.** Low credit band and high EMI burden both increase default risk. Only score dekhna kaafi nahi hai, affordability bhi dekhni chahiye.

## Auditor's note on my own work

In starting I was happy with high accuracy. Later I understood: if 88% loans are good, even a useless model can show high accuracy. Then I studied precision/recall properly. This was my biggest learning in this project.

I also checked results by employment type and region, just to see if any group is getting flagged unfairly. For real use, this needs much more careful checking.

## Open items

- [ ] Try logistic regression properly with train/test split by time
- [ ] Cost calculation: false positive vs missed default
- [ ] Simple scorecard format

Files are in `sql/`, `python/`, `excel/`. Summary dashboard: `dashboard.html`.
