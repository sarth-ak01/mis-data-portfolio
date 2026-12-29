# Credit risk and fraud audit — learning project

Finance background hai mera, isliye loan default wala topic mujhe interesting laga. I made this project to understand how banks check risk, and where simple accuracy can mislead.

Data is fully synthetic: 30,000 loans made by me. Not real bank data, and I have not worked in a bank. This is only my learning project.

## Main findings

- Default rate: 12.1%. So most loans are good, this is class imbalance problem.
- If I keep review threshold 0.20, precision is 31.3% and recall is 49.6%. Means many flagged cases will still be good customers, operations team par load badhega.
- 113 fraud flags came, very small number. These should go for manual checking, not automatic rejection.
- Low credit band and high EMI burden both increase default risk. Only score dekhna kaafi nahi hai, affordability bhi dekhni chahiye.

## Where I got stuck

In starting I was happy with high accuracy. Later I understood, if 88% loans are good, even a useless model can show high accuracy. Then I studied precision/recall properly. This was my biggest learning in this project.

I also checked results by employment type and region, just to see if any group is getting flagged unfairly. For real use, this needs much more careful checking.

## Next

- [ ] Try logistic regression properly with train/test split by time
- [ ] Cost calculation: false positive vs missed default
- [ ] Simple scorecard format

Files are in `sql/`, `python/`, `excel/`. Summary dashboard: `dashboard.html`.
